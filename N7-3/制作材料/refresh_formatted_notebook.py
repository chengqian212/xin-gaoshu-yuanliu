"""组装润色与格式稿；代码未变才原样保留执行状态及全部输出。"""
from pathlib import Path
import copy,json,runpy
import nbformat
from nbconvert import HTMLExporter
P=Path(__file__).resolve().parents[1]
F=P/'notebook/N7-3_振动与共振.ipynb'
old=json.loads(F.read_text(encoding='utf-8'))
assembled,_=runpy.run_path(str(P/'制作材料/build_notebook.py'))['assemble'](P/'制作材料/构建配置.json')
assert [c['id'] for c in old['cells']]==[c['id'] for c in assembled['cells']]
lookup={c['id']:c for c in old['cells']}
for i,c in enumerate(assembled['cells']):
    previous=lookup[c['id']]
    assert previous['cell_type']==c['cell_type']
    if c['cell_type']=='code':
        raw=previous['source'];text=''.join(raw) if isinstance(raw,list) else raw
        assert text==c['source'],f"代码已变化，不能复用输出 {c['id']}"
        assembled['cells'][i]=copy.deepcopy(previous)
assembled['metadata']=copy.deepcopy(old['metadata'])
assembled['metadata']['gaoshu_yuanliu']=json.loads((P/'制作材料/构建配置.json').read_text(encoding='utf-8'))['metadata']['gaoshu_yuanliu']
F.write_text(json.dumps(assembled,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
runpy.run_path(str(P/'制作材料/export_reader.py'))['export_reader'](P)
print('31格原边界与顺序保留，10个代码格的源码、输出和执行计数原样保留。')
