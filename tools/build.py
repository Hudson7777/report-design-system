"""Build the offline design examples from a pinned color archive and local overrides."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import argparse, io, json, re
root=Path(__file__).resolve().parent.parent
load=lambda path:json.loads((root/path).read_text(encoding='utf-8'))
def ensure(cond,message):
 if not cond:raise ValueError(message)
pin=load('colors.lock.json')
profile=load('profiles.json')
raw=(root/'vendor'/Path(pin['path']).name).read_bytes()
ensure(sha256(raw).hexdigest()==pin['sha256'],'Pinned color archive has changed')
with ZipFile(io.BytesIO(raw))as z:
 def text(name):return z.read('report-colors/'+name).decode('utf-8')
 fields=json.loads(text('palette.json'))
 ensure(pin['version']==fields['version'],'Bad baseline version')
 for ln in text('SHA256SUMS').splitlines():
  sha,path=ln.split('  ',1)
  ensure(sha256(z.read('report-colors/'+path)).hexdigest()==sha,'Bad archived file '+path)
 colors=text('styles/colors.css');components=text('styles/components.css');js=text('examples/interactions.js')
 demos={x:text('examples/'+x+'.html')for x in ['daily','choice','essay']}
override=(root/'styles/overrides.css').read_text(encoding='utf-8')
ensure('</style'not in override.lower(),'Overrides must contain CSS only')
outputs={}
for name,src in demos.items():
 # The instance scope stays on the report even when a reader changes theme.
 markup=src.replace('<link rel="stylesheet" href="../styles/colors.css"><link rel="stylesheet" href="../styles/components.css">','<style>'+colors+components+'\n'+override+'</style>')
 markup=markup.replace('<script src="interactions.js"></script>','<script>'+js+'</script>').replace('<article class="cc"','<article data-scene="'+name+'" class="cc"')
 ensure('src="interactions.js"'not in markup and 'styles/colors.css'not in markup,'Missed reference')
 outputs[name]=markup
ensure(set(profile['legacyThemes'])==set(profile['layouts']),'Incomplete profile map')
ensure(set(profile['roles'].values())<=set(fields['shared'])|set(fields['themes']['C07']['values']),'Unknown role')
for scene,path in profile['layouts'].items():
 p=(root/path).resolve()
 ensure((root/'visual').resolve() in p.parents and p.suffix=='.html','Invalid scene path')
 doc=p.read_text(encoding='utf-8')
 theme=profile['legacyThemes'][scene]
 ensure(theme is None or theme in fields['themes'],'Unknown local selection')
 ensure(re.fullmatch('[a-z0-9-]+',scene),'Unknown scene name')
 # Preserve original literals as fallback. Chapter accents are independent from status codes.
 def replace_var(m):
  key,value=m.groups()
  if key not in profile['roles'] or key=='accent' and scene.startswith('weekly'):return m.group()
  return '--'+key+':var(--cc-'+profile['roles'][key]+','+value+')'
 head,style=doc.split('<style>',1);css,body=style.split('</style>',1)
 css=re.sub(r'--([a-z]+):(#[0-9a-fA-F]{6})\b',replace_var,css)
 ensure('var(--cc-'in css,'No binding for '+scene)
 markup=head+'<style>'+colors+'\n'+css+'\n'+override+'</style>'+body
 markup=markup.replace('<body>','<body data-scene="'+scene+'"'+(' data-color="'+theme+'"'if theme else '')+'>',1)
 ensure('data-scene="'in markup,scene)
 outputs[scene]=markup
outdir=root/'examples'
names={'daily':'归档日报','choice':'方案选型','essay':'中文长读','weekly-w49':'周报 W49 · 四章样张'}
for group,prefix in [('weekly','周报 W50'),('decision','工程选型')]:
 for variant,label in [('editorial','主题编辑'),('precision','精密数据'),('aligned','均衡对齐')]:names[group+'-'+variant]=prefix+' · '+label
ensure(set(names)==set(outputs),'Catalog mismatch')
outputs['index']='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>报告样稿目录</title><main><h1>报告样稿目录</h1><p>前三份可直接切换配色。历史样稿保留原样。</p><ol>'+''.join('<li><a href="'+k+'.html">'+names[k]+'</a></li>'for k in outputs)+'</ol></main></html>'
def main():
 cli=argparse.ArgumentParser()
 cli.add_argument('--check',action='store_true')
 options=cli.parse_args()
 ensure(re.fullmatch('[0-9a-f]{40}',pin['commit']),'Pin an upstream commit')
 if not options.check:outdir.mkdir(exist_ok=True)
 for name,markup in outputs.items():
  target=outdir/(name+'.html')
  if options.check:ensure(target.is_file()and target.read_bytes()==markup.encode(),'Stale '+name)
  else:target.write_bytes(markup.encode())
 print('Verified 3 themes, 3 live examples, 7 legacy layouts and 1 catalog.')
if __name__=='__main__':main()

