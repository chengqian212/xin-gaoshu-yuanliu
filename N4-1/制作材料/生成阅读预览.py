from pathlib import Path
import json,re
import nbformat
from nbconvert import HTMLExporter
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parent.parent
P=ROOT/'notebook/N4-1_积分号∫的诞生.ipynb'
nb=nbformat.read(P,4)
exporter=HTMLExporter()
exporter.exclude_input_prompt=True;exporter.exclude_output_prompt=True
html,_=exporter.from_notebook_node(nb)
html=re.sub(r'<script src="https://cdnjs.cloudflare.com/ajax/libs/require.js[^>]+></script>','',html)
config={'tex':{'inlineMath':[['$','$'],['\\(','\\)']],
               'displayMath':[['$$','$$'],['\\[','\\]']]},'svg':{'fontCache':'local'}}
pages_base=nb.metadata.get('publication',{}).get('pages_base','')
mathjax_src=pages_base+'notebook/assets/tex-svg.js' if pages_base else 'assets/tex-svg.js'
scripts='<script>window.MathJax='+json.dumps(config)+';</script><script defer src="'+mathjax_src+'"></script>'
html=re.sub(r'<!-- Load mathjax -->.*?<!-- End of mathjax configuration -->',lambda _:scripts,html,flags=re.S)
page=BeautifulSoup(html,'html.parser')
for module in page.select('script[type="module"]'):
    if 'mermaid' in module.get_text():module.decompose()
first_code=page.select_one('.jp-CodeCell .jp-Cell-inputWrapper')
if first_code:
    fold=page.new_tag('details');title=page.new_tag('summary');title.string='准备代码，运行后可收起'
    first_code.wrap(fold);fold.insert(0,title)
style=page.new_tag('style')
style.string='.jp-Notebook{max-width:1040px;margin:auto;padding:20px}.jp-RenderedHTMLCommon img{display:block;max-width:100%;max-height:300px;object-fit:contain;margin:12px auto}.jp-RenderedHTMLCommon p{line-height:1.8}@media(max-width:600px){.jp-Notebook{padding:10px}}'
page.head.append(style)
P.with_name('阅读预览.html').write_text(str(page),encoding='utf-8')
