"""Build localized public documentation. Does not alter the executable Skill."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
LOCALES=['en','zh','fr','es','it','de','ja','ko']
NAMES=['English','中文','Français','Español','Italiano','Deutsch','日本語','한국어']
T={l:{} for l in LOCALES}
for line in (ROOT/'content/translations.txt').read_text().splitlines():
 k,*values=line.split('|')
 if len(values)!=8 or any(not v for v in values):raise ValueError(k)
 for l,v in zip(LOCALES,values):T[l][k]=v
P=json.loads((ROOT/'content/platform-translations.json').read_text())
REPO='https://github.com/lilingm963/scifig-ai-scientific-figure-skill'
HUB='https://github.com/lilingm963/SciFig-AI'
TEMPLATE='https://github.com/scifig-ai/scientific-poster-and-presentation-templates'
PLUGIN='https://github.com/lilingm963/scifig-plugins'
INTEGRATIONS=json.loads((ROOT/'content/integration-resources.json').read_text())
def suffix(l):return '' if l=='en' else '.'+l
def write(path,text):(ROOT/path).write_text(text.rstrip()+'\n')
for l,t in T.items():
 p=P[l];lang=' · '.join(f'[{n}](README{suffix(a)}.md)' for a,n in zip(LOCALES,NAMES))
 text=f'# SciFig Scientific Figure Skill\n\n{lang}\n\n{t["intro"]}\n\n{p["skillBody"]}\n\n'+f'## {t["install"]}\n\n{t["installBody"]}\n\n```bash\nnpx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global\n```\n\n'+f'## {t["usage"]}\n\n{t["usageBody"]}\n\n'+f'[{p["examples"]}]({HUB}/blob/main/examples/README{suffix(l)}.md)\n\n'+f'![SciFig](assets/examples/sketch-to-figure-workflow.webp)\n\n'+f'## {t["limits"]}\n\n{t["limitsBody"]}\n\n'+f'## {p["workspace"]}\n\n'
 for name,key in [('Illustration','illustration'),('DataChart','datachart'),('FlowChart','flowchart')]:text+=f'### {name}\n\n{p[key]}\n\n'
 text+=f'```bash\npython3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"\n```\n\n[SKILL.md](skills/scifig-scientific-figure/SKILL.md)\n\n'
 text+=p['review']+'\n\n'+f'## {p["resources"]}\n\n'+f'- [SciFig](https://scifig.ai/{"" if l=="en" else l+"/"}?ref=github-skill)\n- [{p["templates"]}]({TEMPLATE})\n- [{p["media"]}]({HUB}/blob/main/docs/media-library{suffix(l)}.md)\n- [GitHub]({HUB})\n\n'+f'## {p["license"]}\n\n{t["licenseBody"]}\n\n[MIT](LICENSE)\n'
 integration=INTEGRATIONS[l];base='https://scifig.ai/'+('' if l=='en' else l+'/')
 text+=f'\n## {integration["integrationTitle"]}\n\n{integration["integrationBody"]}\n\n'+f'- [{integration["pluginAction"]}]({PLUGIN})\n- [{integration["developersAction"]}]({base}developers)\n- [{integration["installAction"]}]({base}developers/mcp/install.md)\n- [{integration["apiAction"]}]({base}docs/api)\n'
 write('README'+suffix(l)+'.md',text)
 # ReadTheDocs keeps its published root and search verification file.
 doc=text.replace(f'README{suffix(l)}.md',f'{REPO}/blob/main/README{suffix(l)}.md')
 for a in LOCALES:doc=doc.replace(f'](README{suffix(a)}.md)',f']({REPO}/blob/main/README{suffix(a)}.md)')
 doc=doc.replace('](skills/',f']({REPO}/blob/main/skills/')
 doc=doc.replace('](assets/',f']({REPO}/raw/main/assets/').replace('](LICENSE)',f']({REPO}/blob/main/LICENSE)')
 write('docs/'+('index.md' if l=='en' else l+'.md'),doc)
write('README_zh.md',(ROOT/'README.zh.md').read_text().rstrip())
print('Generated eight README and ReadTheDocs languages; Skill implementation preserved.')
