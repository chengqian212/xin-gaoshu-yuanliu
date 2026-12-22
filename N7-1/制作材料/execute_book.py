"""在全新内核中运行已组装的Notebook，然后导出阅读页。"""
from pathlib import Path
import re, json, hashlib, os, tempfile, asyncio
import nbformat
from urllib.parse import quote
from nbclient import NotebookClient
from build import export_preview

ROOT=Path(__file__).resolve().parents[1]
profile=tempfile.TemporaryDirectory(prefix='n71-ipython-')
os.environ['IPYTHONDIR']=profile.name
if os.name=='nt':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
path=ROOT/'notebook/N7-1_悬链线.ipynb'
book=nbformat.read(path,as_version=4)
NotebookClient(book,timeout=120,kernel_name='calculus-origins',resources={'metadata':{'path':str(path.parent)}}).execute()
nbformat.write(book,path)
export_preview(book)
report={'revision':book.metadata['revision'],'kernel':'calculus-origins','code_cells':[
    {'id':c.id,'execution_count':c.execution_count,'errors':[o for o in c.outputs if o.output_type=='error']}
    for c in book.cells if c.cell_type=='code'],'notebook_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
assert not any(c['errors'] for c in report['code_cells'])
(ROOT/'制作材料/最终内核运行.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('Fresh kernel executed',len(report['code_cells']),'code cells; exported reading page.')
profile.cleanup()
