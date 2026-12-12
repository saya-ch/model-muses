import re, pathlib, subprocess, sys

t = pathlib.Path('README.md').read_text(encoding='utf-8')
head = subprocess.run(['git', 'show', 'HEAD:README.md'], capture_output=True, text=True, encoding='utf-8').stdout

keys = ['DeepSeek', 'GPT 出自', 'Claude 出自', 'Kimi 来自', 'GLM 出自', 'Muse', 'Suno 是', 'Nano Banana']
for k in keys:
    cur = re.search('<td>' + re.escape(k) + '.*?</td>', t, re.S)
    old = re.search('<td>' + re.escape(k) + '.*?</td>', head, re.S)
    c = cur.group(0).count('<a href') if cur else -1
    o = old.group(0).count('<a href') if old else -1
    txt = len(re.sub('<[^>]+>', '', cur.group(0))) if cur else 0
    flag = '⚠ 链接变少' if c < o else ''
    print(f'{k:14s} 现在{c:3d}条 改前{o:3d}条 字数{txt:4d} {flag}')
