#!/usr/bin/env python3
"""外链体检：校验 README 与 docs/ 中出现的全部 http(s) 链接。

判定规则
  200 / 3xx  → 正常
  401 / 403  → 反爬或需登录，浏览器通常可访问，记入「待人工确认」而非失效
  429        → 触发限流，同样记入「待人工确认」
  404 / 410  → 真失效
  其余异常    → 网络抖动，记入「待人工确认」

用法：
  python scripts/check_links.py                # 输出到 stdout
  python scripts/check_links.py --output r.md  # 同时写入 Markdown 报告
退出码：存在真失效链接时为 1，否则为 0。
"""

import argparse
import concurrent.futures as futures
import glob
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "scripts", "dead-links.txt")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
TIMEOUT = 20
# 文档里出现的、指向仓库自身或明显非资源页的链接，不做校验
SKIP_PREFIX = (
    "https://github.com/saya-ch/model-muses",
    "https://github.com/saya-ch/",
    "mailto:",
)

# URL 里可以出现成对的括号（Wikipedia 的 `Foo_(bar)` 很常见），
# 但孤立的 `)` 是句末标点、必须截断；用「普通字符 | 成对括号组」的结构匹配。
URL_RE = re.compile(
    r"https?://(?:[^\s\"'`<>｜（）〔〕【】()]|\([^\s()]*\))+")

# 句末常见标点；`]`/`}`/中文括号等永远不是 URL 的一部分
TRAILING_PUNCT = ".,;>/]}\u3002\uff0c\uff09\u3011\u3015`"


def clean_url(raw):
    """去掉 URL 末尾混进来的句末标点（`URL_RE` 已保证括号成对）。"""
    return raw.rstrip(TRAILING_PUNCT)


def collect_urls():
    urls = {}
    targets = [os.path.join(ROOT, "README.md")] + sorted(
        glob.glob(os.path.join(ROOT, "docs", "*.md")))
    for path in targets:
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        with open(path, encoding="utf-8") as fh:
            for raw in URL_RE.findall(fh.read()):
                url = clean_url(raw)
                if not url or url.startswith(SKIP_PREFIX):
                    continue
                # 含占位符的模板链接（如 <role>/<hash>），不是可访问的真实地址
                if any(ch in url for ch in "<>{}"):
                    continue
                # raw 只服务文件，目录型路径必然 404，属说明性引用
                if "raw.githubusercontent.com" in url and url.endswith("/originals"):
                    continue
                urls.setdefault(url, set()).add(rel)
    return urls


def encode_url(url):
    """把非 ASCII 字符（如中文路径）百分号编码，urllib 遇到会直接抛
    UnicodeEncodeError。已编码的部分不能再编一次（%E5 会被当成普通字符），
    所以逐段只处理含非 ASCII 的片段。"""
    parts = urllib.parse.urlsplit(url)
    safe = "/%:@!$&'()*+,;=~?#[]"
    path = urllib.parse.quote(parts.path, safe=safe)
    query = urllib.parse.quote(parts.query, safe=safe + "?")
    return urllib.parse.urlunsplit(
        (parts.scheme, parts.netloc, path, query, parts.fragment))


def probe(url, attempts=3, timeout=TIMEOUT):
    """HTTP 状态码是确定结论，直接返回；仅网络异常才重试。"""
    last = "未知异常"
    try:
        url = encode_url(url)
    except Exception:
        pass
    for attempt in range(attempts):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return url, resp.status, ""
        except urllib.error.HTTPError as exc:
            return url, exc.code, ""
        except Exception as exc:  # 网络异常、超时、DNS
            last = type(exc).__name__
            if attempt < attempts - 1:
                time.sleep(1.5 * (attempt + 1))
    return url, None, last


def load_registry():
    """已登记失效的链接：原站删页、上游改地址，条目要留档但链接修不了。"""
    dead = {}
    if not os.path.exists(REGISTRY):
        return dead
    with open(REGISTRY, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            url, _, note = line.partition("#")
            if url.strip().startswith("http"):
                dead[url.strip()] = note.strip()
    return dead


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", help="Markdown 报告输出路径")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=TIMEOUT,
                    help=f"单次请求超时秒数（默认 {TIMEOUT}）")
    args = ap.parse_args()

    registry = load_registry()
    urls = collect_urls()
    registered = sorted(u for u in urls if u in registry)
    urls = {u: where for u, where in urls.items() if u not in registry}
    if not urls and not registered:
        print("未收集到任何链接")
        return 0

    with futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda u: probe(u, timeout=args.timeout), sorted(urls)))
        revived = [u for u, status, _ in
                   pool.map(lambda u: probe(u, timeout=args.timeout), registered)
                   if status == 200 or (status and 300 <= status < 400)]

    dead, uncertain, ok = [], [], 0
    for url, status, err in results:
        if status == 200 or (status and 300 <= status < 400):
            ok += 1
        elif status in (401, 403, 429):
            uncertain.append((url, status))
        elif status in (404, 410):
            dead.append((url, status))
        else:
            uncertain.append((url, err or "未知异常"))

    print(f"共 {len(urls)} 条链接：正常 {ok} · 失效 {len(dead)} · 待人工确认 {len(uncertain)}"
          + (f" · 已登记失效 {len(registered)} 条（跳过）" if registered else ""))
    if dead:
        print("\n[失效]")
        for url, code in dead:
            print(f"  {code}  {url}")
    if uncertain:
        print("\n[待人工确认]")
        for url, code in uncertain:
            print(f"  {code}  {url}")
    if revived:
        print("\n[已登记失效但其实能访问了，建议从 scripts/dead-links.txt 移除]")
        for url in revived:
            print(f"  200  {url}")

    if args.output:
        lines = [
            "## 外链体检报告",
            "",
            f"自动检测 **{len(urls)}** 条链接：正常 {ok} · 失效 {len(dead)} · 待人工确认 {len(uncertain)}。",
            "",
        ]
        if registered:
            lines += [f"另有 **{len(registered)}** 条已登记失效，跳过探测（见 `scripts/dead-links.txt`）。", ""]
        if revived:
            lines += ["### 已登记失效但当前可访问（建议移出登记）", ""]
            lines += [f"- <{url}>" for url in revived]
            lines.append("")
        if dead:
            lines += ["### 失效链接", "", "| 状态 | 链接 | 出现位置 |", "| --- | --- | --- |"]
            for url, code in dead:
                where = "、".join(sorted(urls[url]))
                lines.append(f"| {code} | <{url}> | {where} |")
            lines.append("")
        if uncertain:
            lines += ["### 待人工确认（多为反爬或网络抖动）", ""]
            for url, code in uncertain:
                lines.append(f"- `{code}` <{url}>")
            lines.append("")
        with open(args.output, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(lines))

    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main())
