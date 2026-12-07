"""导出当前Notebook，公式组件跟随本单元发布配置。"""
from pathlib import Path
import json,re
import nbformat
from nbconvert import HTMLExporter
from bs4 import BeautifulSoup
def export_reader(root):
 root=Path(root);nbpath=root/'notebook/N7-3_振动与共振.ipynb'
 html,_=HTMLExporter().from_notebook_node(nbformat.read(nbpath,as_version=4))
 config=root/'制作材料/GitHub发布配置.json'
 if config.is_file():
  settings=json.loads(config.read_text(encoding='utf-8'))
  options={'tex':{'inlineMath':[['$','$'],['\\(','\\)']],
    'displayMath':[['$$','$$'],['\\[','\\]']],'processEscapes':True},'svg':{'fontCache':'local'}}
  block='<script>window.MathJax='+json.dumps(options)+';</script>\n<script defer src="'+settings['mathjax_url']+'"></script>'
  html,n=re.subn(r'<!-- Load mathjax -->.*?<!-- End of mathjax configuration -->',lambda m:block,html,flags=re.S)
  assert n==1,'未找到公式配置边界'
  html=re.sub(r'<script[^>]*src="https://[^\"]*require[^\"]*"[^>]*></script>','',html)
  html=re.sub(r'<script type="module">.*?</script>','',html,flags=re.S)
 soup=BeautifulSoup(html,'html.parser');prep=soup.find(id='cell-id=prepare')
 wrapper=prep.find('div',class_='jp-Cell-inputWrapper') if prep else None
 if wrapper:
  details=soup.new_tag('details');summary=soup.new_tag('summary');summary.string='准备格源码'
  wrapper.wrap(details);details.insert(0,summary)
 (root/'notebook/阅读预览.html').write_text(str(soup),encoding='utf-8')
if __name__=='__main__':export_reader(Path(__file__).resolve().parents[1])
