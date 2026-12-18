from pathlib import Path
import sys, subprocess, json, zipfile, hashlib
root=Path(__file__).resolve().parent.parent
subprocess.run([sys.executable,'-B',str(root/'tools/build.py'),'--check'],check=True)
profile=json.loads((root/'profiles.json').read_text())
for p in (root/'archive').glob('*.zip'):
 with zipfile.ZipFile(p)as z:
  if z.testzip():raise ValueError(p)
for name,path in profile['layouts'].items():
 original=(root/path).read_text(encoding='utf8')
 new=(root/'examples'/(name+'.html')).read_text(encoding='utf8')
 if original.split('<body>',1)[1]!=new.split('<body ',1)[1].split('>',1)[1]:raise ValueError('Content changed: '+name)
for n in ['daily','choice','essay']:
 text=(root/'examples'/(n+'.html')).read_text(encoding='utf8')
 if not all('data-color="'+p+'"' in text for p in ['C07','C12','C15']):raise ValueError(n)
print('Archive, scene bodies and generated themes verified.')
