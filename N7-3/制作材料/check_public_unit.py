"""发布版独立核验，不读取项目外路径或旧稿。"""
from pathlib import Path
import json,re
import nbformat
def check(root):
 root=Path(root);pc=json.loads((root/'制作材料/GitHub发布配置.json').read_text(encoding='utf-8'))
 manifest=json.loads((root/'素材清单.json').read_text(encoding='utf-8'))
 config=json.loads((root/'制作材料/构建配置.json').read_text(encoding='utf-8'))
 nb=nbformat.read(root/config['notebook'],as_version=4)
 assert len(nb.cells)==len(config['cells'])==31
 for c,e in zip(nb.cells,config['cells']):
  assert c.id==e['id'] and c.source==(root/e['path']).read_text(encoding='utf-8')
  if c.cell_type=='markdown':assert not re.search(r'\.\./(?:图示|交互|游戏|视频)/',c.source)
 for r in manifest['resources']:
  assert r['storage']=='github' and r['path']==r['url']
  assert r['path']==pc['resource_urls'][r['local_path'].removeprefix('../')]
  assert (root/'notebook'/r['local_path']).resolve().is_file()
  assert any(r['path'] in c.source for c in nb.cells if c.cell_type=='markdown')
 for name in pc['runtime_files']:assert (root/name).is_file()
 count=lambda kind:sum(r['type'] in kind for r in manifest['resources'])
 assert count(['image'])==26 and count(['video'])==1 and count(['interactive','game'])==3
 assert len(manifest['learning_design']['experiments'])==6
 assert sum(c.cell_type=='code' for c in nb.cells)==10
 assert all(not any(o.output_type=='error' for o in c.outputs) for c in nb.cells if c.cell_type=='code')
 report={'version':pc['version'],'cells':31,'code_cells':10,'body_experiments':6,'images':26,'HTML':3,'video':1,
  'source_and_notebook_match':True,'local_asset_insertions':0,'errors':[]}
 return report
if __name__=='__main__':print(json.dumps(check(Path(__file__).resolve().parents[1]),ensure_ascii=False,indent=2))
