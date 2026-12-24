#!/usr/bin/env python3
"""CI 覆盖判定：GitHub paths 语义匹配 + workflow 静态清单解析。

这是「反向断言」和「分类器」的共同真源：

  scripts/verify_counts.py  反向断言 —— scripts/ 下每个被跟踪的 .py 都必须有
                             workflow 覆盖（防止新增脚本后 CI 静默不跑）
  scripts/ci_classify.py   分类器 —— 判定本次改动命中哪些校验

为什么不用 PyYAML：CI runner 上没有 PyYAML，而且 YAML 1.1 会把 `on:` 解析成
布尔 True 键（别去 safe_load 之后找 'on'）。所以这里手写行扫描，只解析需要的
那点结构：on: 块里有哪些事件、push/pull_request 下有没有 paths、事件里有没有
paths-ignore、workflow_dispatch/schedule 在不在。

为什么全部按静态清单判断：workflow 级 paths 匹配的是「改动的文件」；push 事件
下 github 上下文给的路径信息不可靠，PR 事件下根本没有路径信息。所以判定一律
自己算，不依赖运行时上下文。

只用标准库。
"""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW_DIR = ".github/workflows"

# 事件名 -> 校验名。workflow 里跑了这个脚本，就算会跑这项校验。
VALIDATOR_CHECKS = {
    "verify_counts.py": "counts",
    "build_thumbs.py": "thumbs",
    "check_links.py": "links",
}


# ---------------------------------------------------------------- 路径通配

def glob_to_regex(pattern):
    """把 GitHub paths 的通配模式翻译成正则。

    GitHub 语义（不是 gitignore）：
      *  匹配零个或多个字符，但不跨 /
      ** 匹配零个或多个任意字符，跨目录层级
      ?  匹配一个字符（不跨 /）
      +  重复前一个字符一次或多次
      [] 字符组
    """
    out = []
    i = 0
    n = len(pattern)
    while i < n:
        ch = pattern[i]
        if ch == "*":
            if i + 1 < n and pattern[i + 1] == "*":
                if i + 2 < n and pattern[i + 2] == "/":
                    # **/ 跨零个或多个目录层级
                    out.append("(?:[^/]+/)*")
                    i += 3
                else:
                    out.append(".*")
                    i += 2
                continue
            out.append("[^/]*")
            i += 1
            continue
        if ch == "?":
            out.append("[^/]")
            i += 1
            continue
        if ch == "+":
            # 重复前一个字符；前一个不是单字符就当普通字符处理
            if out and len(out[-1]) == 1:
                out[-1] = out[-1] + "+"
            else:
                out.append(re.escape(ch))
            i += 1
            continue
        if ch == "[":
            end = pattern.find("]", i + 1)
            if end == -1:
                out.append(re.escape(ch))
                i += 1
                continue
            body = pattern[i + 1:end]
            if body.startswith("!"):
                body = "^" + body[1:]
            out.append("[" + body + "]")
            i = end + 1
            continue
        out.append(re.escape(ch))
        i += 1
    return "^" + "".join(out) + "$"


def paths_match(pattern, path):
    """单个 paths 模式是否命中该文件路径。

    只处理单条正模式的通配语义。`!` 前缀的排除语义在 match_paths() 里处理：
    排除项不是「匹配器」，交给这里反而会把它读成正则里的字面量。
    """
    return re.match(glob_to_regex(pattern), path) is not None


def match_paths(patterns, path):
    """一组 paths 过滤是否命中某文件。

    规则：先算正模式集合（至少命中一个），再减掉被 `!` 负模式排除的部分。
    只有负模式、没有正模式时，正集合视为「全匹配」—— 也就是只剩排除效果。
    """
    positives = [p for p in patterns if not p.startswith("!")]
    negatives = [p[1:] for p in patterns if p.startswith("!")]
    if positives and not any(paths_match(p, path) for p in positives):
        return False
    return not any(paths_match(n, path) for n in negatives)


# ---------------------------------------------------------------- YAML 扫描

def _indent_of(line):
    return len(line) - len(line.lstrip(" "))


def _clean_lines(text):
    """(缩进, 内容) 列表，去掉空行与整行注释。"""
    out = []
    for raw in text.splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        out.append((_indent_of(raw), s))
    return out


def _unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _flow_list(value):
    inner = value.strip().lstrip("[").rstrip("]")
    return [_unquote(part) for part in inner.split(",") if part.strip()]


def _parse_on_block(block):
    """解析 on: 块 -> {事件名: {"paths": [...] | None, "paths-ignore": [...] | None}}"""
    events = {}
    if not block:
        return events
    event_indent = min(ind for ind, _ in block)
    i = 0
    while i < len(block):
        ind, content = block[i]
        if ind != event_indent:
            i += 1
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:(.*)$", content)
        if not m:
            i += 1
            continue
        name = m.group(1)
        j = i + 1
        sub = []
        while j < len(block) and block[j][0] > event_indent:
            sub.append(block[j])
            j += 1
        info = {"paths": None, "paths-ignore": None}
        for k, (sind, scontent) in enumerate(sub):
            km = re.match(r"^(paths-ignore|paths)\s*:(.*)$", scontent)
            if not km:
                continue
            key = km.group(1)
            inline = km.group(2).strip()
            if inline:
                info[key] = _flow_list(inline)
                continue
            items = []
            for lind, lcontent in sub[k + 1:]:
                if lind <= sind:
                    break
                if lcontent.startswith("- "):
                    items.append(_unquote(lcontent[2:]))
                elif lcontent == "-":
                    items.append("")
                else:
                    break
            info[key] = items
        events[name] = info
        i = j
    return events


def _scripts_run(text):
    """这个 workflow 的 run 命令里真的执行了哪些 scripts/*.py。

    存的是带 .py 的文件名，和 Path(script).name 对得上。

    只认 run 命令行（行里有 python），不认 paths 清单里那一行 ——
    「被 paths 触发」和「真的跑它」是两件事，混在一起会算错覆盖。
    """
    found = set()
    for raw in text.splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if "python" not in s:
            continue
        for m in re.finditer(r"scripts/([A-Za-z0-9_]+\.py)", s):
            found.add(m.group(1))
    return found


def parse_workflow(text):
    """解析单个 workflow 文件的文本。"""
    lines = _clean_lines(text)
    name = ""
    for ind, content in lines:
        if ind == 0 and not name:
            m = re.match(r"^name\s*:(.*)$", content)
            if m:
                name = _unquote(m.group(1))
    events = {}
    for idx, (ind, content) in enumerate(lines):
        if ind != 0:
            continue
        if re.match(r"^on\s*:", content):
            block = []
            for bind, bcontent in lines[idx + 1:]:
                if bind == 0:
                    break
                block.append((bind, bcontent))
            events = _parse_on_block(block)
            break
    return {
        "name": name,
        "events": events,
        "runs": _scripts_run(text),
    }


def parse_workflows(root=None):
    """仓库里所有 workflow 的静态清单。"""
    root = Path(root) if root else ROOT
    out = []
    folder = root / WORKFLOW_DIR
    if not folder.is_dir():
        return out
    for path in sorted(list(folder.glob("*.yml")) + list(folder.glob("*.yaml"))):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        info = parse_workflow(text)
        info["file"] = path.relative_to(root).as_posix()
        info["always_on"] = _always_on(info)
        info["scheduled"] = _scheduled(info)
        out.append(info)
    return out


# ---------------------------------------------------------------- 覆盖判定

PUSH_LIKE = ("push", "pull_request", "pull_request_target")


def _paths_cover(workflow, path):
    """这个 workflow 有没有某个 push/PR 事件的 paths 命中该文件。"""
    for ev in PUSH_LIKE:
        info = workflow["events"].get(ev)
        if not info:
            continue
        paths = info.get("paths")
        if paths is None:
            continue
        if match_paths(paths, path):
            return True
    return False


def _always_on(workflow):
    """有没有 push/PR 事件不带任何路径过滤（每次 push/PR 都跑）。"""
    for ev in PUSH_LIKE:
        info = workflow["events"].get(ev)
        if not info:
            continue
        if info.get("paths") is None and info.get("paths-ignore") is None:
            return True
    return False


def _scheduled(workflow):
    return "schedule" in workflow["events"]


def workflow_paths_match(workflow, path):
    """这个 workflow 的 paths 有没有命中该文件（只看 push/PR 事件的 paths）。"""
    return _paths_cover(workflow, path)


def workflow_triggers(workflow, path):
    """改动这个文件会不会触发这个 workflow（静态判断）。"""
    for ev in PUSH_LIKE:
        info = workflow["events"].get(ev)
        if not info:
            continue
        paths = info.get("paths")
        ignore = info.get("paths-ignore")
        if paths is None and ignore is None:
            return True
        if paths is not None and match_paths(paths, path):
            return True
        if ignore is not None and not match_paths(ignore, path):
            return True
    return False


def script_coverage(workflows, script_rel):
    """一个 scripts/*.py 的覆盖情况。

    直接覆盖：某个 workflow 的 paths 命中它 —— 改它就会触发 CI。
    间接覆盖：某个 always-on 或 schedule 的 workflow 真的执行了它 —— 不靠
      paths 也会被跑到（只是没那么勤）。

    两类分开报：一个脚本可能两类都有（比如既在 consistency.yml 的 paths 里，
    又被 link-check.yml 这个定时任务执行）。covered = 两类至少有一类。
    """
    name = Path(script_rel).name
    direct = [w for w in workflows if _paths_cover(w, script_rel)]
    indirect = [w for w in workflows
                if (_always_on(w) or _scheduled(w)) and name in w["runs"]]
    executed_by = [w for w in workflows if name in w["runs"]]
    return {
        "direct": direct,
        "indirect": indirect,
        "executed_by": executed_by,
        "covered": bool(direct or indirect),
    }


def workflow_coverage(workflows, workflow_rel):
    """改动某个 workflow 文件本身会不会触发 CI。

    triggers = 会因此触发的 workflow（paths 命中它，或是 always-on 的）。
    always_on = 仓库里 always-on 的 workflow（那条兜底线）——
      它的存在与否是独立的全局事实，单独报。
    """
    direct = [w for w in workflows if _paths_cover(w, workflow_rel)]
    always = [w for w in workflows if _always_on(w)]
    triggers = [w for w in workflows if workflow_triggers(w, workflow_rel)]
    return {
        "direct": direct,
        "always_on": always,
        "triggers": triggers,
        "covered": bool(triggers),
    }


def checks_of(workflow):
    """这个 workflow 会跑哪些校验（按 VALIDATOR_CHECKS 映射）。"""
    out = []
    for script, check in VALIDATOR_CHECKS.items():
        if script in workflow["runs"]:
            out.append(check)
    return out


# ---------------------------------------------------------------- 自测

# (模式, 文件路径, 期望)
PATTERN_CASES = [
    ("README.md", "README.md", True),
    ("README.md", "docs/README.md", False),
    ("README.md", "README.md.txt", False),
    ("docs/**.md", "docs/画廊.md", True),
    ("docs/**.md", "docs/画廊/索引.md", True),
    ("docs/**.md", "docs/画廊.md.txt", False),
    ("docs/**.md", "README.md", False),
    ("docs/*.md", "docs/画廊.md", True),
    ("docs/*.md", "docs/画廊/索引.md", False),
    ("原画/**", "原画/画廊/立绘/001.jpg", True),
    ("原画/**", "原画/001-ref.jpg", True),
    ("原画/**", "docs/画廊.md", False),
    ("scripts/verify_counts.py", "scripts/verify_counts.py", True),
    ("scripts/verify_counts.py", "scripts/verify_counts.pyx", False),
    ("scripts/verify_counts.py", "scripts/build_thumbs.py", False),
    ("scripts/*.py", "scripts/verify_counts.py", True),
    ("scripts/*.py", "scripts/sub/verify_counts.py", False),
    ("scripts/**", "scripts/sub/verify_counts.py", True),
    (".github/workflows/**", ".github/workflows/ci-status.yml", True),
    (".github/workflows/**", ".github/workflows/nested/a.yml", True),
    ("**", "a/b/c.txt", True),
    ("a/**/b", "a/b", True),
    ("a/**/b", "a/x/y/b", True),
]

# (模式组, 文件路径, 期望)
FILTER_CASES = [
    (["scripts/**"], "scripts/verify_counts.py", True),
    (["scripts/**"], "README.md", False),
    (["scripts/**", "!scripts/build_thumbs.py"], "scripts/build_thumbs.py", False),
    (["scripts/**", "!scripts/build_thumbs.py"], "scripts/verify_counts.py", True),
    (["!scripts/**"], "README.md", True),
    (["!scripts/**"], "scripts/verify_counts.py", False),
    (["README.md", "docs/**.md"], "docs/画廊.md", True),
    (["README.md", "docs/**.md"], "原画/001-ref.jpg", False),
]


def selftest():
    """paths 语义自测：正例反例成对。返回失败描述列表（空 = 全过）。"""
    fails = []
    for pattern, path, expected in PATTERN_CASES:
        got = paths_match(pattern, path)
        if got != expected:
            fails.append(f"paths_match({pattern!r}, {path!r}) 应为 {expected}，实得 {got}")
    for patterns, path, expected in FILTER_CASES:
        got = match_paths(patterns, path)
        if got != expected:
            fails.append(f"match_paths({patterns!r}, {path!r}) 应为 {expected}，实得 {got}")
    return fails


# ---------------------------------------------------------------- git 辅助

def git_ls_files(root=None, paths=("scripts", ".github/workflows")):
    """列出被 git 跟踪的文件。git 不可用时返回 (None, 原因)。"""
    root = Path(root) if root else ROOT
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-files", "--full-name", "--"] + list(paths),
            capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError) as exc:
        return None, f"git 调用失败：{exc}"
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip()
        return None, f"git ls-files 返回码 {proc.returncode}：{err}"
    try:
        text = proc.stdout.decode("utf-8")
    except UnicodeDecodeError as exc:
        return None, f"git ls-files 输出不是 UTF-8：{exc}"
    files = [p for p in text.splitlines() if p.strip()]
    return files, None


if __name__ == "__main__":
    fails = selftest()
    if fails:
        print(f"[失败] paths 语义自测 {len(fails)} 条不符：")
        for item in fails:
            print(f"  - {item}")
        raise SystemExit(1)
    print(f"[通过] paths 语义自测 {len(PATTERN_CASES) + len(FILTER_CASES)} 组全对")
