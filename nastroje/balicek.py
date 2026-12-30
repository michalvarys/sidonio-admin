from pathlib import Path
import json,re,zipfile,sys,yaml
def check(ok,why):
 if not ok: raise ValueError(why)
idx=json.loads(Path('.agents/plugins/marketplace.json').read_text())
entry,=idx['plugins']
base=Path(entry['source']['path'])
m=json.loads((base/'plugin.json').read_text())
check(m['name']==base.name==entry['name']=='sidonio-admin','Identita pluginu')
v=m['version']
check(re.fullmatch(r'\d+\.\d+\.\d+',v),'Verze')
if sys.argv[1:]:
 check(tuple(map(int,v.split('.')))>tuple(map(int,sys.argv[1].split('.'))),'Zvyš verzi')
ui=m['extensions']['com.openai']['interface']
check(len(ui['shortDescription'])<=30,'Popis')
files=[base/'plugin.json']
skills=sorted((base/'skills').glob('*/SKILL.md'))
check(len(skills)==5,'Počet skillů')
for p in skills:
 s=p.read_text()
 meta=yaml.safe_load(s.split('---',2)[1])
 check(meta['name']==p.parent.name and isinstance(meta['description'],str),str(p))
 refs={p.parent/x for x in re.findall(r'\]\((references/[^)]+)\)',s)}
 check(refs==set((p.parent/'references').glob('*.md')),str(refs.symmetric_difference(set((p.parent/'references').glob('*.md')))))
 files.extend([p,*sorted(refs)])
for p in files:
 check(p.is_file() and not p.is_symlink() and base.resolve() in p.resolve().parents,str(p))
 if p.suffix=='.md':
  check(not re.search(r'-----BEGIN .*PRIVATE KEY|/Volumes/|/Users/|sk-[A-Za-z0-9]{24}|sediment://',p.read_text()),str(p))
dest=Path('dist')
dest.mkdir(exist_ok=True)
z=dest/f'sidonio-admin-{v}.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as a:
 for p in files:a.write(p,p.relative_to(base))
with zipfile.ZipFile(z) as a:
 check(a.testzip() is None and all(a.read(str(p.relative_to(base)))==p.read_bytes() for p in files),'Obsah ZIP')
print(z,len(files),'souborů')
