#!/usr/bin/env python3
"""改动分类：判定本次改动命中哪些校验。

这个脚本只做判定，不跑校验本身。它的输出给两类消费者：

  1. .github/workflows/ci-status.yml —— 一个永远触发的轻量 workflow，
     只跑本脚本，然后把结论报成人话。它不带 paths 过滤，所以任何改动
     都会跑一次，用来回答「这次改动到底有没有被任何校验碰到」。

  2. 其它 workflow 的 if: —— 通过 $GITHUB_OUTPUT 给出 run_counts /
     run_thumbs / run_links / run_traffic 与 mode。

fail-open 是硬要求
  任何异常路径（git 命令失败、输出不是 UTF-8、事件文件解析失败、
  路径不在分类表里、拿不到完整历史或完整 diff、改到的脚本没有任何
  workflow 覆盖）都必须输出「全跑」并 exit 0。绝不能让下游的 if 把
  一次崩溃当成「这次不用验」—— 宁可全跑，也不能因为分类器自己出错
  就静默跳过校验。

用法
  python scripts/ci_classify.py                 # 从环境变量（GITHUB_*）推断改动范围
  python scripts/ci_classify.py --base <sha> --head <sha>
  python scripts/ci_classify.py --files a,b,c   # 直接给文件列表（自测用）

退出码恒为 0。
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ci_paths  # noqa: E402  （同目录模块，要先把 scripts/ 放进 sys.path）

ALL_CHECKS = ("counts", "thumbs", "links", "traffic")

# 路径 -> 这次改动牵动哪些校验。按顺序取第一条命中的规则。
# 路径不在表里 -> 走「全跑」（见 classify_files）。
RULES = (
    ("README.md", ("counts", "links")),
    ("docs/**.md", ("counts", "links")),
    ("原画/**", ("counts", "thumbs")),
    ("scripts/verify_counts.py", ("counts",)),
    ("scripts/build_thumbs.py", ("thumbs",)),
    ("scripts/check_links.py", ("links",)),
    ("scripts/traffic_snapshot.py", ("traffic",)),
    ("scripts/build_gallery_index.py", ("counts", "links")),
    ("scripts/ci_paths.py", ("counts",)),
    ("scripts/ci_classify.py", ALL_CHECKS),
    ("scripts/audit.py", ("counts", "links")),
    ("scripts/cnt.py", ()),
    ("scripts/**.py", ("counts",)),
    (".github/workflows/**.yml", ALL_CHECKS),
    (".github/workflows/**.yaml", ALL_CHECKS),
    (".github/**", ("counts",)),
    ("LICENSE", ()),
    (".gitignore", ()),
    (".gitattributes", ()),
    ("assets/**", ()),
)


class ClassificationError(Exception):
    """分类器自己搞不定的情况 —— 一律按「全跑」处理。"""


def _git(args, check=True):
    """跑 git。返回 CompletedProcess（stdout 是 bytes，交给调用方按 UTF-8 严格解码）。"""
    proc = subprocess.run(
        ["git", "-C", str(ROOT), "-c", "core.quotepath=false"] + list(args),
        capture_output=True, timeout=120)
    if check and proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip()
        raise ClassificationError(f"git {' '.join(args)} 失败：{err}")
    return proc


def _git_text(args, check=True):
    """跑 git 并按 UTF-8 严格解码 stdout。"""
    return _text(_git(args, check=check).stdout)


def _text(raw):
    """严格按 UTF-8 解码 —— 解不动就抛，让上层走「全跑」。"""
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ClassificationError(f"git 输出不是 UTF-8：{exc}")


def ensure_full_history():
    """浅克隆拿不到完整历史 —— 先试着补全，补不了就「全跑」。"""
    shallow = _git_text(["rev-parse", "--is-shallow-repository"]).strip()
    if shallow != "true":
        return
    _git(["fetch", "--unshallow"], check=False)
    again = _git_text(["rev-parse", "--is-shallow-repository"]).strip()
    if again == "true":
        raise ClassificationError("浅克隆且补不全历史")


def _exists(sha):
    return _git(["cat-file", "-e", f"{sha}^{{commit}}"], check=False).returncode == 0


def merge_base(base, head):
    """自己算 merge-base —— 不指望 github 上下文给路径信息。"""
    out = _git_text(["merge-base", base, head], check=False).strip()
    if not out:
        raise ClassificationError(f"算不出 {base[:8]}..{head[:8]} 的 merge-base")
    return out


def resolve_range(args):
    """返回 (base, head, kind)。kind: pr / push。"""
    if args.base and args.head:
        return args.base, args.head, args.kind

    payload = {}
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if event_path:
        p = Path(event_path)
        if not p.is_file():
            raise ClassificationError(f"事件文件不存在：{event_path}")
        try:
            payload = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError, UnicodeDecodeError) as exc:
            raise ClassificationError(f"事件文件解析失败：{exc}")
        if not isinstance(payload, dict):
            raise ClassificationError("事件文件不是 JSON 对象")

    pr = payload.get("pull_request")
    if isinstance(pr, dict):
        base = pr.get("base", {}).get("sha")
        head = pr.get("head", {}).get("sha")
        if not base or not head:
            raise ClassificationError("PR 事件里没有 base/head 的 sha")
        return base, head, "pr"

    before = payload.get("before")
    after = payload.get("after")
    if before and after:
        if set(before) == {"0"}:
            raise ClassificationError("这是新分支的第一次 push，没有可比较的 base")
        return before, after, "push"

    base_ref = os.environ.get("GITHUB_BASE_REF")
    head = os.environ.get("GITHUB_SHA")
    if base_ref and head:
        for candidate in (f"origin/{base_ref}", base_ref):
            try:
                sha = _git_text(["rev-parse", candidate]).strip()
            except ClassificationError:
                continue
            if sha:
                return sha, head, "pr"
        raise ClassificationError(f"找不到 base 分支 {base_ref}")

    raise ClassificationError("拿不到 base/head（没有事件文件，也没有 GITHUB_BASE_REF）")


def changed_files(base, head, kind):
    """列出这次改动碰到的文件。拿不到完整 diff 就抛（上层走「全跑」）。"""
    for sha in (base, head):
        if not _exists(sha):
            raise ClassificationError(f"本地没有 {sha[:12]} 这个提交")
    ensure_full_history()
    if kind == "pr":
        # PR：取 merge-base 到 head，跟「这次 PR 改了什么」对齐
        left = merge_base(base, head)
    else:
        left = base
    files = [line for line in _git_text(["diff", "--name-only", left, head]).splitlines()
             if line.strip()]
    return files


def classify_files(files):
    """返回 (checks, unknown)。unknown 非空 -> 走「全跑」。"""
    checks = set()
    unknown = []
    for rel in files:
        hit = None
        for pattern, mapping in RULES:
            if ci_paths.paths_match(pattern, rel):
                hit = mapping
                break
        if hit is None:
            unknown.append(rel)
            continue
        checks.update(hit)
    return checks, unknown


def audit_coverage(files, workflows):
    """查这次改到的脚本有没有 workflow 覆盖。

    这条在防什么：workflow 的 paths 是手工维护的清单，新增脚本时忘了加，
    那个脚本的改动就静默地不触发任何 CI。所以只要改到了没被覆盖的脚本，
    就当作「判不准」—— 按全跑处理，而不是当作「这次不用验」。
    """
    orphans = []
    for rel in files:
        if not (rel.startswith("scripts/") and rel.endswith(".py")):
            continue
        if not ci_paths.script_coverage(workflows, rel)["covered"]:
            orphans.append(rel)
    return orphans


def triggered_workflows(files):
    """按 paths 判断：这次改动会触发哪些 workflow、这些 workflow 会跑哪些校验。

    只看 paths，不看 branches 之类的窄化条件 —— 分支过滤只会让触发更少，
    不会更多，这里取宽的一边，报出去的是「至少会跑这些」。
    """
    workflows = ci_paths.parse_workflows(ROOT)
    hits = []
    for wf in workflows:
        if any(ci_paths.workflow_triggers(wf, rel) for rel in files):
            hits.append((wf, ci_paths.checks_of(wf)))
    return workflows, hits


def _fmt(items):
    return "、".join(items) if items else "无"


def build_report(files, checks, unknown, orphans, hits, mode, reason):
    """拼出给人看的结论。mode: targeted / all。"""
    lines = []

    if mode == "all" and not files:
        # 异常路径：连改了什么都判不出来
        lines.append(f"[分类] 改动范围判定失败：{reason}")
        lines.append("[影响] 全跑")
        lines.append(f"[结论] 无法判定改动范围（{reason}）—— 按全跑处理：所有校验都跑。")
        return lines, lines[-1]

    shown = files[:20]
    lines.append(f"[分类] 本次改动 {len(files)} 个文件：{'、'.join(shown)}"
                 + ("……" if len(files) > len(shown) else ""))
    if unknown:
        lines.append(f"[分类] 有文件不在分类表里：{'、'.join(unknown)}")
    if orphans:
        lines.append(f"[分类] 有脚本没被任何 workflow 覆盖：{'、'.join(orphans)}")
    lines.append(f"[影响] {_fmt(sorted(checks))}")

    for wf, wf_checks in hits:
        lines.append(f"[触发] {wf['file']} → {_fmt(wf_checks)}")

    # 会跑校验的 workflow 与只会播报的 workflow 分开算
    checking = [(wf, cs) for wf, cs in hits if cs]
    talking = [wf for wf, cs in hits if not cs]
    run_checks = sorted({c for _, cs in checking for c in cs})

    if mode == "all":
        # 判不准就不猜：全跑，并把「为什么判不准」和「怎么改」写清楚
        lines.append("[影响] 全跑")
        if orphans:
            lines.append(f"[结论] 改到的脚本没被任何 workflow 覆盖，按全跑处理："
                         f"所有校验都跑 —— 请把 {'、'.join(orphans)} "
                         f"加进 .github/workflows/consistency.yml 的 paths。")
        elif unknown:
            lines.append(f"[结论] 有文件不在分类表里，按全跑处理：所有校验都跑 "
                         f"（{'、'.join(unknown)}）。")
        else:
            lines.append(f"[结论] 无法判定改动范围（{reason}）—— 按全跑处理：所有校验都跑。")
        return lines, lines[-1]

    if checking:
        trigger_text = "、".join(f"{wf['file']}（{_fmt(cs)}）" for wf, cs in checking)
        summary = (f"本次改动影响 {_fmt(sorted(checks)) or '无'}；"
                   f"将触发 {trigger_text}；将跑 {_fmt(run_checks)}。")
    else:
        summary = "本次改动未命中任何校验。"
        if talking:
            summary += ("只有 " + "、".join(wf["file"] for wf in talking)
                        + " 会跑，但它只做播报、不做校验 —— "
                          "若这是意外，请检查 .github/workflows/ 的 paths 清单。")
        else:
            summary += "若这是意外，请检查 .github/workflows/ 的 paths 清单。"
    lines.append(f"[结论] {summary}")
    return lines, summary


def emit(lines, summary, mode, checks, hits):
    """打印 + 写 $GITHUB_OUTPUT（供下游 workflow 的 if: 用）。"""
    for line in lines:
        print(line)

    run_checks = {c for _, cs in hits for c in cs}
    if mode == "all":
        run_checks = set(ALL_CHECKS)

    out_path = os.environ.get("GITHUB_OUTPUT")
    if out_path:
        values = {
            "mode": mode,
            "summary": summary.replace("\n", " "),
            "checks": ",".join(sorted(checks)) if mode != "all" else ",".join(ALL_CHECKS),
            "run_checks": ",".join(sorted(run_checks)),
        }
        for check in ALL_CHECKS:
            values[f"run_{check}"] = "true" if check in run_checks else "false"
        try:
            with open(out_path, "a", encoding="utf-8") as fh:
                for key, value in values.items():
                    fh.write(f"{key}={value}\n")
        except OSError as exc:
            print(f"[注意] 写 $GITHUB_OUTPUT 失败：{exc}")


def main():
    parser = argparse.ArgumentParser(description="判定本次改动命中哪些校验")
    parser.add_argument("--base", help="base commit（不给就从 GITHUB_* 推断）")
    parser.add_argument("--head", help="head commit")
    parser.add_argument("--kind", choices=("pr", "push"), default="pr",
                        help="diff 方式：pr 取 merge-base，push 直接 before..after")
    parser.add_argument("--files", help="直接给改动文件列表（逗号分隔，自测用）")
    args = parser.parse_args()

    try:
        if args.files:
            files = [f.strip() for f in args.files.split(",") if f.strip()]
        else:
            base, head, kind = resolve_range(args)
            files = changed_files(base, head, kind)
        checks, unknown = classify_files(files)
        workflows, hits = triggered_workflows(files)
        orphans = audit_coverage(files, workflows)
        if unknown:
            mode = "all"
            reason = f"{'、'.join(unknown)} 不在分类表里"
        elif orphans:
            mode = "all"
            reason = f"{'、'.join(orphans)} 没被任何 workflow 覆盖"
        else:
            mode = "targeted"
            reason = ""
    except ClassificationError as exc:
        files, checks, unknown, orphans, hits = [], set(), [], [], []
        mode = "all"
        reason = str(exc)
    except Exception as exc:  # 兜底：分类器自己出错，也不能让下游当成「跳过」
        files, checks, unknown, orphans, hits = [], set(), [], [], []
        mode = "all"
        reason = f"分类器异常：{exc}"

    lines, summary = build_report(files, checks, unknown, orphans, hits, mode, reason)
    emit(lines, summary, mode, checks, hits)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # 最后一道兜底
        print(f"[分类] 改动范围判定失败：分类器异常：{exc}")
        print("[影响] 全跑")
        print("[结论] 无法判定改动范围（分类器异常）—— 按全跑处理：所有校验都跑。")
        sys.exit(0)
