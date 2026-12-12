import re, pathlib, sys
t = pathlib.Path('README.md').read_text(encoding='utf-8')
key = sys.argv[1] if len(sys.argv) > 1 else 'OpenCode'
m = re.search('<td>' + re.escape(key) + '.*?</td>', t, re.S)
if not m:
    print('未找到', key); raise SystemExit(1)
txt = re.sub('<[^>]+>', '', m.group(0))
print(len(txt))
print(txt)
