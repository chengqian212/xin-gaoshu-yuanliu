"""Export the executed notebook as an reading preview with GitHub asset links."""
from pathlib import Path
import nbformat
from nbconvert import HTMLExporter
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
notebook=nbformat.read(ROOT/'notebook/N3-3_泰勒与多项式近似.ipynb',as_version=4)
exporter=HTMLExporter(template_name='lab')
exporter.exclude_input_prompt=True
exporter.exclude_output_prompt=True
body,_=exporter.from_notebook_node(notebook)
soup=BeautifulSoup(body,'html.parser')
preparation=soup.find(id='cell-id=prepare')
if preparation:
    wrapper=preparation.select_one('.jp-Cell-inputWrapper')
    if wrapper:
        folded=soup.new_tag('details')
        summary=soup.new_tag('summary');summary.string='准备代码'
        wrapper.wrap(folded);folded.insert(0,summary)
for script in list(soup.find_all('script')):
    script.decompose()
configuration=soup.new_tag('script')
configuration.string=r"window.MathJax={tex:{inlineMath:[['$','$'],['\\(','\\)']],displayMath:[['$$','$$'],['\\[','\\]']]},svg:{fontCache:'local'},options:{enableMenu:false}};"
soup.head.append(configuration)
renderer=soup.new_tag('script',src='https://chengqian212.github.io/xin-gaoshu-yuanliu/N3-3/%E9%A2%84%E8%A7%88/vendor/tex-svg-full.js',defer='defer')
soup.head.append(renderer)
body=str(soup)
style='''<style>
body { background:#faf9f5; color:#203f48; }
#notebook-container, main { max-width:1080px; margin:auto; }
.jp-RenderedHTMLCommon { font-size:16px; line-height:1.85; }
details { border-left:3px solid #b8cbd0; margin:12px 0; padding:8px 15px; background:#f4f7f6; }
summary { color:#245e70; cursor:pointer; }
.jp-RenderedImage img { max-width:100%; height:auto; }
.jp-RenderedHTMLCommon table { display:block; max-width:100%; overflow-x:auto; }
.jp-CodeCell { margin:12px 0 25px; }
pre { font-size:13px; }
a[href="#frontier"] { white-space:nowrap; }
</style>'''
body=body.replace('</head>',style+'</head>')
preview=ROOT/'预览';preview.mkdir(exist_ok=True)
(preview/'N3-3_泰勒与多项式近似.html').write_text(body,encoding='utf-8')
print('Preview exported, output cells retained')
