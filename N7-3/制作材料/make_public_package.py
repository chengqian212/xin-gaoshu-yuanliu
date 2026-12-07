"""只打包教材、素材及可复建源码；内部报告留在本地。"""
from pathlib import Path
import hashlib,json,zipfile
KEEP={'build_notebook.py','构建配置.json','GitHub发布配置.json','refresh_formatted_notebook.py','export_reader.py',
 'bundle_interactions.py','make_public_package.py','check_public_unit.py','configure_r3.py',
 'draw_figures.py','draw_revision.py','resonance_scene.py'}
def public_files(root):
 root=Path(root)
 for f in sorted(root.rglob('*')):
  if not f.is_file():continue
  rel=f.relative_to(root)
  if any(x in {'__pycache__','.ipynb_checkpoints','动画导出','动画预览'} for x in rel.parts):continue
  allowed=rel.parts[0] in {'源稿','图示','交互','游戏','视频','资源','问题轨道'}
  allowed|=rel.as_posix() in {'README.md','requirements.txt','requirements-dev.txt','素材清单.json',
    'notebook/N7-3_振动与共振.ipynb','notebook/阅读预览.html'}
  allowed|=rel.parts[0]=='制作材料' and (f.name in KEEP or rel.as_posix().startswith('制作材料/交互源/'))
  if allowed:yield f
def make_package(root):
 root=Path(root);files=list(public_files(root))
 sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
 identity={'version':'r4-GitHub-20261207','files':{f.relative_to(root).as_posix():sha(f) for f in files}}
 record=root/'制作材料/公开发布文件身份.json';record.write_text(json.dumps(identity,ensure_ascii=False,indent=2),encoding='utf-8')
 files.append(record);target=root.parent/(root.name+'_完整资源包.zip')
 with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for f in files:z.write(f,root.name+'/'+f.relative_to(root).as_posix())
 with zipfile.ZipFile(target) as z:assert z.testzip() is None
 digest=target.with_suffix('.zip.sha256');digest.write_text(sha(target)+'  '+target.name+'\n',encoding='utf-8')
 return {'archive':str(target),'sha256':sha(target),'files':len(files),'bytes':target.stat().st_size}
if __name__=='__main__':print(json.dumps(make_package(Path(__file__).resolve().parents[1]),ensure_ascii=False,indent=2))
