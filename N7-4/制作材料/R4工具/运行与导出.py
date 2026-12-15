from pathlib import Path
import sys,json,time,base64,re,hashlib
ROOT=Path(__file__).resolve().parents[2]
PROJECT=ROOT.parents[1]
sys.path.insert(0,str(Path(__file__).parent))
sys.path.append(str(PROJECT/'tools'))
from build_notebook import build
import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter
from nbconvert.preprocessors import TagRemovePreprocessor

nbpath=ROOT/'notebook/N7-4_狐狸与兔子.ipynb'
export_only='--export-only' in sys.argv
if not export_only:build(ROOT/'制作材料/构建配置.json',nbpath,True)
nb=nbformat.read(nbpath,as_version=4)
if export_only:
    mapping=json.loads((ROOT/'制作材料/构建配置.json').read_text(encoding='utf8'))['cells']
    existing={c.id:c for c in nb.cells}
    updated=[]
    for entry in mapping:
        source=(ROOT/entry['path']).read_text(encoding='utf8')
        cell=existing.get(entry['id'])
        if entry['cell_type']=='code':
            assert cell is not None and cell.source==source
        else:
            if cell is None:cell=nbformat.v4.new_markdown_cell(id=entry['id'])
            cell.source=source
        updated.append(cell)
    nb.cells=updated
    nb.metadata.update(json.loads((ROOT/'制作材料/构建配置.json').read_text(encoding='utf8'))['metadata'])
start=time.time()
client=NotebookClient(nb,timeout=180,startup_timeout=45,resources={'metadata':{'path':str(nbpath.parent)}})
client.on_cell_start=lambda **kw:print('RUN',kw['cell_index'],flush=True)
if not export_only:client.execute()
nbformat.write(nb,nbpath)
outputs=ROOT/'制作材料/R4输出';outputs.mkdir(exist_ok=True)
for c in nb.cells:
    for j,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}):(outputs/f'{c.id}-{j}.png').write_bytes(base64.b64decode(o.data['image/png']))
exporter=HTMLExporter();exporter.exclude_output_prompt=True
exporter.register_preprocessor(TagRemovePreprocessor(remove_input_tags={'hide-input'},enabled=True),enabled=True)
body,_=exporter.from_notebook_node(nb)
body=body.replace('<title>Notebook</title>','<title>7-4 狐狸与兔子</title>')
body=re.sub(r'<script type="module">.*?</script>','',body,flags=re.S)
body=re.sub(r'<script src="https://[^\"]+"[^>]*>.*?</script>','',body,flags=re.S)
mathjax_url='../阅读支持/tex-svg.js'
publication_path=ROOT/'制作材料/GitHub发布配置.json'
if publication_path.exists():
    publication=json.loads(publication_path.read_text(encoding='utf8'))
    if publication.get('enabled'):
        from urllib.parse import quote
        mathjax_url=publication['pages_base']+quote('阅读支持/tex-svg.js',safe='/')
mathjax='''<script>window.MathJax={tex:{inlineMath:[['$','$']],displayMath:[['$$','$$']],processEscapes:true},svg:{fontCache:'global'}};</script><script defer src="'''+mathjax_url+'''"></script>'''
body=re.sub(r'<!-- Load mathjax -->.*?<!-- End of mathjax configuration -->',lambda _:mathjax,body,flags=re.S)
(nbpath.parent/'狐狸与兔子_阅读预览.html').write_text(body,encoding='utf8')
# The top-level entry redirects so relative media stays relative to notebook/.
(ROOT/'阅读预览.html').write_text('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=notebook/狐狸与兔子_阅读预览.html"><title>狐狸与兔子</title><a href="notebook/狐狸与兔子_阅读预览.html">打开本单元阅读稿</a></html>',encoding='utf8')
report={'version':'R4-20261215','method':'全新Jupyter内核按阅读顺序执行全部代码格' if not export_only else '仅更新Markdown；逐格源码相同，复用同版执行输出','elapsed_seconds':time.time()-start,'notebook_sha256':hashlib.sha256(nbpath.read_bytes()).hexdigest(),'cells':[{'id':c.id,'execution_count':c.execution_count,'output_count':len(c.outputs)} for c in nb.cells if c.cell_type=='code'],'errors':0}
(ROOT/('制作材料/证据/R4从头运行.json' if not export_only else '制作材料/证据/R4文字更新导出.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('Executed and exported',flush=True)
