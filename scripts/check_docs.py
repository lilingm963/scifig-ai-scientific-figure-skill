"""Check synchronized public translations and repository-local links."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
LOCALES=['en','zh','fr','es','it','de','ja','ko']
def validate(text):
 keys=set()
 for line in text.splitlines():
  key,*values=line.split('|')
  if key in keys or len(values)!=8 or any(not v.strip() for v in values):raise ValueError(key)
  keys.add(key)
 return keys
assert validate('key|a|b|c|d|e|f|g|h')=={'key'}
try:validate('key|a|b|c|d|e|f|g|')
except ValueError:pass
else:raise AssertionError('empty translation accepted')
keys=validate((ROOT/'content/translations.txt').read_text());assert len(keys)<=100
shared=json.loads((ROOT/'content/platform-translations.json').read_text())
assert set(shared)==set(LOCALES)
for locale in LOCALES:
 assert set(shared[locale])==set(shared['en'])
 assert all(isinstance(v,str) and v.strip() for v in shared[locale].values())
for path in [*ROOT.glob('README*.md'),*ROOT.glob('docs/*.md')]:
 for url in re.findall(r'\]\(([^)]+)\)',path.read_text()):
  if not url.startswith(('https://','#')):assert (path.parent/url).exists(),(path,url)
print('PASS: 8-language new and shared keys, nonempty values, and all local documentation links.')
