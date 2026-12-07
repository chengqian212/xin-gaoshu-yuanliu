from pathlib import Path
import re
import nbformat
from nbconvert import HTMLExporter

root=Path(__file__).resolve().parents[1]
nbfile=root/'notebook'/f'{root.name}.ipynb'
nb=nbformat.read(nbfile,as_version=4)
html,_=HTMLExporter(template_name='lab').from_notebook_node(nb)
# 本单元没有控件依赖；公式渲染使用随包的固定版本，不请求CDN。
html=re.sub(r'<script\b[^>]*>[\s\S]*?</script>','',html,flags=re.I)
config={
    'tex':{'inlineMath':[['$','$'],['\\(','\\)']],
           'displayMath':[['$$','$$'],['\\[','\\]']]},
    'options':{'enableMenu':False}
}
import json
addition='<style>img{max-width:100%;height:auto}details{margin:.7em 0}pre{overflow-x:auto}</style>'
addition+='<script>window.MathJax='+json.dumps(config)+';</script>'
addition+='<script defer src="https://chengqian212.github.io/xin-gaoshu-yuanliu/N5-2/notebook/%E8%BF%90%E8%A1%8C%E4%BE%9D%E8%B5%96/tex-svg-full.js"></script>'
html=html.replace('</head>',addition+'</head>')
(root/'notebook/阅读预览.html').write_text(html,encoding='utf-8')
print('Offline reading preview ready')
