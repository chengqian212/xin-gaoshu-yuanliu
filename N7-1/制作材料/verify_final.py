"""当前正式版的参数/判分/数学/引用验证；浏览器证据单独记录。"""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import json, math, re, hashlib, subprocess, ast
import numpy as np
import sympy as sp
import nbformat
from urllib.parse import unquote
from PIL import Image
from bs4 import BeautifulSoup
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

U=Path(__file__).resolve().parents[1]
src=(U/'源稿/实验.py').read_text(encoding='utf-8')
chunks=re.split(r'^# %% (\w+)\s*$',src,flags=re.M)
blocks={chunks[i]:chunks[i+1] for i in range(1,len(chunks),2)}
space={}; log=StringIO(); results=[]
with redirect_stdout(log):exec(blocks['setup'],space)
def run(name,replacements=()):
    code=blocks[name]
    for old,new in replacements:
        assert old in code,(name,old)
        code=code.replace(old,new)
    with redirect_stdout(log):exec(compile(code,name,'exec'),space)
    plt.close('all')
def record(kind,**kw):results.append({'kind':kind,**kw})

# C1期望使用高精度SymPy，从独立指数公式算出。
for a,r in [(1,1),(1,.5),(1,.25),(.25,.375),(2,.1),(2,1)]:
    expected=float(sp.N(sp.Rational(str(a))*(sp.cosh(sp.Rational(str(r))/sp.Rational(str(a)))-1)-sp.Rational(str(r))**2/(2*sp.Rational(str(a))),50))
    run('exp02',[('a02, r02 = 1.0, 1.0',f'a02, r02 = {a!r}, {r!r}')])
    assert space['checks']['7-1-C1']['state']=='未作答'
    run('exp02',[('a02, r02 = 1.0, 1.0',f'a02, r02 = {a!r}, {r!r}'),('answer_gap = None',f'answer_gap = {expected!r}')])
    assert space['checks']['7-1-C1']['state']=='数据通过'
    record('C1',a=a,r=r,independent_expected=expected,state='数据通过')
for a in [1,2]:run('exp04',[('a04 = 1.0',f'a04 = {a}')]);record('EX04',a=a,result='ran')
for d,w,ls in [(1,1,[2.1,2.4,3]),(1,1,[1.9,2,2.4]),(.5,.5,[.95,1,1.02,2]),(2,5,[3.9,4,4.08,8])]:
    run('exp07',[('d, w = 1.0, 1.0',f'd, w = {d}, {w}'),('L_values = [2.1, 2.4, 3.0]',f'L_values = {ls!r}')])
    record('EX07',d=d,w=w,lengths=ls,result='ran')
for L in [1.9,2,2.1,2.4,3,4]:
    result=space['solve_chain'](1,L)
    if result['a'] is not None:
        # 先独立求无量纲根，再比对被测求解器。
        z=sp.nsolve(sp.sinh(sp.Symbol('z'))/sp.Symbol('z')-sp.Rational(str(L))/2,1.0,prec=50)
        expected=float(1/z)
        assert abs(result['a']-expected)<1e-11
    record('chain',L=L,**result)
for x,C in [(math.e,0),(math.e,1),(.5,-2),(4,2)]:
    expected=float(sp.N(sp.log(sp.Float(x,50))+sp.Float(C,50)+1,40))
    run('exp09',[('x09, C09 = math.e, 0.0',f'x09, C09 = {x!r}, {C!r}'),('answer_slope = None',f'answer_slope = {expected!r}')])
    assert space['checks']['7-1-C3']['state']=='数据通过'
    record('C3',x=x,C=C,independent_expected=expected,state='数据通过')
for pid,tol in [('7-1-C1',1e-8),('7-1-C3',1e-5)]:
    # 精确可表示的零期望隔离测试严格阈值，实际非零期望用内外邻域补充。
    probes=[(None,'未作答'),(True,'输入无效'),([], '输入无效'),('2','输入无效'),(float('inf'),'输入无效'),
            (0,'数据通过'),(tol,'数据通过'),(-tol,'数据通过'),
            (math.nextafter(tol,math.inf),'需要再核对'),(-math.nextafter(tol,math.inf),'需要再核对')]
    for answer,expected in probes:
        with redirect_stdout(log):space['numeric_check'](pid,(1,1),answer,0,tol)
        state=space['checks'][pid]['state'];assert state.startswith(expected)
        record('answer_path',task=pid,input=repr(answer),expected=expected,actual=state)

# 答对→改变参数→旧答案失效→重新作答，以及汇总的参数失效提醒。
run('exp02',[('answer_gap = None','answer_gap = 0.04308063481524378')])
assert space['checks']['7-1-C1']['state']=='数据通过'
space['r02']=.5;run('completion')
assert '参数已改变' in space['rows'][0][1]
run('exp02',[('a02, r02 = 1.0, 1.0','a02, r02 = 1.0, 0.5'),('answer_gap = None','answer_gap = 0.04308063481524378')])
assert space['checks']['7-1-C1']['state']=='需要再核对'
run('exp02',[('a02, r02 = 1.0, 1.0','a02, r02 = 1.0, 0.5'),('answer_gap = None','answer_gap = 0.002625965206380785')])
assert space['checks']['7-1-C1']['state']=='数据通过'
run('exp09',[('answer_slope = None','answer_slope = 2')])
space['C09']=1;run('completion');assert '参数已改变' in space['rows'][1][1]
run('exp09',[('x09, C09 = math.e, 0.0','x09, C09 = math.e, 1'),('answer_slope = None','answer_slope = 2')])
assert space['checks']['7-1-C3']['state']=='需要再核对'
run('exp09',[('x09, C09 = math.e, 0.0','x09, C09 = math.e, 1'),('answer_slope = None','answer_slope = 3')])
assert space['checks']['7-1-C3']['state']=='数据通过'
record('completion_invalidation',result='C1/C3参数失效、旧答案拒绝与重新作答通过')
for n in [12,24]:
    run('p5_experiment',[('N = 12',f'N = {n}')])
    rows=space['rows']; assert rows[0][4]=='符合' and rows[1][4]=='符合' and rows[2][4]=='不符合'
    expectedA=-2.4*math.sqrt(1.2**2-1)/2
    expectedB=expectedA/6
    assert abs(rows[0][5]-expectedA)<1e-12 and abs(rows[1][5]-expectedB)<1e-12
    record('P5',N=n,expectedA=expectedA,expectedB=expectedB,result='长度与独立V形几何能量一致')

book=nbformat.read(U/'notebook/N7-1_悬链线.ipynb',as_version=4);nbformat.validate(book)
ids={c.id for c in book.cells};manifest=json.loads((U/'素材清单.json').read_text(encoding='utf-8'))
assert len(ids)==len(book.cells)
images=[r for r in manifest['resources'] if r['type']=='image']
assert len(images)==23 and len(manifest['resources'])==25
digests=[]
for item in manifest['resources']:
    file=(U/'notebook'/item['path']).resolve();assert file.is_file(),file
    assert item['cell_id'] in ids
    if item['type']=='image':
        with Image.open(file) as image:assert image.format=='PNG' and image.width>=1200
        digests.append(hashlib.sha256(file.read_bytes()).hexdigest())
    if item['type']=='video':
        assert (U/'notebook'/item['source_path']).is_file()
assert len(digests)==len(set(digests))
for c in book.cells:
    if c.cell_type=='code':assert c.execution_count and not any(o.output_type=='error' for o in c.outputs)
    if c.cell_type=='markdown':
        assert not any(s in c.source for s in ['待制作','初稿：','制作阶段提供','图稿待'])
        assert c.source.count('<details>')==c.source.count('</details>')
        for link in re.findall(r'\]\(([^)]+)\)',c.source):
            if not link.startswith(('http:','https:','#')):assert (U/'notebook'/link).is_file(),link
html=(U/'阅读预览.html').read_text(encoding='utf-8');soup=BeautifulSoup(html,'html.parser')
missing=[]
for tag in soup.select('img[src],video[src],script[src]'):
    ref=tag.get('src','')
    if ref.startswith(('data:','http:','https:')):continue
    if not (U/unquote(ref)).is_file():missing.append(ref)
assert not missing,missing
assert len(soup.select('details'))==21
poster=soup.select_one('video')['poster']
if poster.startswith('https://'):
    assert poster==next(r['url'] for r in images if r['id']=='F7-1-force')
    assert all(r['storage']=='url' and r['url'].startswith('https://') for r in manifest['resources'])
else:
    assert (U/unquote(poster)).is_file()
md=(U/'源稿/正文.md').read_text(encoding='utf-8')
assert not any(t in md for t in ['同济','核心计算','链段重量与长度','射线上的斜率','相同斜率与不同高度'])
assert all(re.match(r'### (?:🧠 思维实验|预测题|代码实验|前沿问题卡|实验结果核对)',h) for h in md.splitlines() if h.startswith('### '))
for cid,expected in [('task02','代码实验 EX02'),('task04','代码实验 EX04'),('task07','代码实验 EX07'),('task09','代码实验 EX09'),('card-p5','代码实验 EX-P5')]:
    cell=next(c for c in book.cells if c.id==cid)
    assert expected in cell.source
record('task_names',result='仅保留预测题、思维实验、代码实验、前沿问题卡，全部实验正式命名')
gaps=[float(sp.N(sp.cosh(sp.Rational(str(r)))-1-sp.Rational(str(r))**2/2,50)) for r in [1,.5,.25]]
ratios=[gaps[i+1]/gaps[i] for i in range(2)]
assert all(abs(v-1/16)<abs(v-c) for v in ratios for c in [1/2,1/4])
record('Y1',ratios=ratios,nearest_option='C：约为1/16，非精确比例')
pp=sp.Symbol('p',real=True)
assert sp.simplify(sp.diff(sp.log(pp+sp.sqrt(1+pp**2)),pp)-1/sp.sqrt(1+pp**2))==0
record('proof_log',result='对数函数对p求导，与分离变量积分核对一致')
xx=sp.Symbol('x',real=True); aa=sp.Symbol('a',positive=True)
yy=aa*(sp.cosh(xx/aa)-1); ss=aa*sp.sinh(xx/aa)
assert sp.simplify(sp.diff(yy,xx)-ss/aa)==0
assert sp.simplify(sp.diff(ss,xx)-sp.cosh(xx/aa))==0
assert sp.simplify(sp.diff(yy,xx,2)**2-(1+sp.diff(yy,xx)**2)/aa**2)==0
record('proof_height_arc',result='高度、斜率、弧长求导关系与平方恒等式一致；正根由cosh为正保证')
media=subprocess.run(['ffmpeg','-hide_banner','-i',str(U/'视频/V7-1a.mp4')],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr
assert '00:02:00.00' in media
report={'revision':book.metadata['revision'],'structural_status':'passed','acceptance_status':'not_evaluated',
        'paths_checked':results,'code_cells':7,'PNG_count':23,'unique_PNG_digests':len(set(digests)),
        'HTML_count':1,'video_duration_seconds':120,'missing_local_resources':missing,'folds':21,
        'scope':'数学与参数/答题路径、资源及结构；浏览器与教学验收见单元记录及最终前端核验.json'}
(U/'制作材料/最终功能核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'checks':len(results),'images':len(images),'missing':missing,'status':'passed'},ensure_ascii=False))
