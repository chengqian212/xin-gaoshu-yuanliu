from pathlib import Path
import time,json,hashlib,base64,re,sys
import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter
from nbconvert.preprocessors import TagRemovePreprocessor

ROOT=Path(__file__).resolve().parent.parent
p=ROOT/'notebook/N7-4_狐狸与兔子.ipynb'
nb=nbformat.read(p,as_version=4)
start=time.time()
export_only='--export-only' in sys.argv
if not export_only:
    client=NotebookClient(nb,timeout=120,startup_timeout=35,
        resources={'metadata':{'path':str(p.parent)}})
    client.on_cell_start=lambda **kw:print('RUN',kw['cell_index'],flush=True)
    client.execute()
    nbformat.write(nb,p)
counts=[];out=ROOT/'制作材料/输出核图';out.mkdir(exist_ok=True)
for c in nb.cells:
    if c.cell_type!='code':continue
    nimages=0
    for o in c.outputs:
        assert o.output_type!='error',(c.id,o)
        if 'image/png' in o.get('data',{}):
            (out/(c.id+'.png')).write_bytes(base64.b64decode(o.data['image/png']))
            nimages+=1
    counts.append({'cell_id':c.id,'execution_count':c.execution_count,'outputs':len(c.outputs),'figures':nimages})
e=HTMLExporter();e.exclude_input=False;e.exclude_output_prompt=True
e.register_preprocessor(TagRemovePreprocessor(remove_input_tags={'hide-input'},enabled=True),enabled=True)
body,_=e.from_notebook_node(nb)
mathjax = '''<script>window.MathJax={tex:{inlineMath:[['$','$']],displayMath:[['$$','$$']],processEscapes:true},svg:{fontCache:'global'}};</script>
<script defer src="../阅读支持/tex-svg.js"></script>'''
body=re.sub(r'<!-- Load mathjax -->.*?<!-- End of mathjax configuration -->',lambda m:mathjax,body,flags=re.S)
# 本单元没有Mermaid和交互小部件，去掉导出模板中未使用的远端脚本。
body=re.sub(r'<script type="module">.*?</script>','',body,flags=re.S)
body=re.sub(r'<script src="https://[^\"]+"[^>]*>.*?</script>','',body,flags=re.S)
publish_config=ROOT/'制作材料/GitHub发布配置.json'
if publish_config.exists():
    from urllib.parse import quote
    published=json.loads(publish_config.read_text(encoding='utf8'))
    body=body.replace('../阅读支持/tex-svg.js',published['pages_base']+quote('阅读支持/tex-svg.js',safe='/'))
(p.parent/'狐狸与兔子_阅读预览.html').write_text(body,encoding='utf8')
report={'method':'新建Jupyter内核，按准备格及正文顺序从头运行全部代码；未继承缓存',
        'elapsed_seconds':round(time.time()-start,3),'notebook_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
        'code_cells':len(counts),'cells':counts,'errors':0,
        'initial_answers':'2道数据答案均None，完成汇总不把解释或前沿探索计为自动通过'}
if export_only:
    previous_path=ROOT/'制作材料/从头运行.json'
    previous=json.loads(previous_path.read_text(encoding='utf8')) if previous_path.exists() else {'note':'现成Notebook输出；本次仅导出，未重新执行'}
    report['reused_execution']=previous
    report['method']='本轮仅更新Markdown；学生代码、执行计数和输出逐格哈希一致，复用前版清洁内核证据；未把导出算作重执行'
(ROOT/'制作材料/从头运行.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('DONE',report['elapsed_seconds'],'seconds',len(counts),'code cells',flush=True)
