from pathlib import Path
import sys,json,ast,contextlib,io,math,hashlib,time
import matplotlib
matplotlib.use('Agg')
import numpy as np
import sympy as sp
import nbformat
from nbclient import NotebookClient

unit=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
f=unit/'notebook/N4-2_积不出来的积分.ipynb'
n=nbformat.read(f,as_version=4)
start=time.time()
NotebookClient(n,timeout=120,kernel_name='python3',resources={'metadata':{'path':str(f.parent)}}).execute()
nbformat.write(n,f)
print('clean notebook execution complete',flush=True)
codes={c.id:c.source for c in n.cells if c.cell_type=='code'}
assert len(codes)==8
ns={};exec(codes['setup'],ns);ns['plt'].show=lambda:None
tests=[]
def test(cid,params,expected,explain,raises=None):
    tree=ast.parse(codes[cid])
    for node in tree.body:
        if not isinstance(node,ast.Assign):continue
        names=[]
        for t in node.targets:
            names.extend([t.id] if isinstance(t,ast.Name) else [v.id for v in t.elts] if isinstance(t,(ast.Tuple,ast.List)) else [])
        if names and all(k in params for k in names):
            vals=[ast.Subscript(value=ast.Name(id='_case',ctx=ast.Load()),slice=ast.Constant(k),ctx=ast.Load()) for k in names]
            node.value=vals[0] if len(vals)==1 else ast.Tuple(elts=vals,ctx=ast.Load())
    ast.fix_missing_locations(tree);ns['_case']=params
    try:
        with contextlib.redirect_stdout(io.StringIO()):exec(compile(tree,cid,'exec'),ns)
        passed=raises is None and bool(expected(ns));error=None
    except Exception as e:
        passed=raises is not None and isinstance(e,raises);error=f'{type(e).__name__}: {e}'
    ns['plt'].close('all')
    row={'cell':cid,'parameters':params,'expected':explain,'passed':passed,'exception':error};tests.append(row)
    assert passed,row

for params,state in [
 ({'p':1,'q':1,'A':0,'B':0,'answer':None},'未作答'),
 ({'p':1,'q':1,'A':4,'B':-3,'answer':[4,-3]},'系数检查通过'),
 ({'p':2,'q':-1,'A':4,'B':-3,'answer':[4,-3]},'系数未通过'),
 ({'p':2,'q':-1,'A':5,'B':-3,'answer':[5,-3]},'系数检查通过'),
 ({'p':2,'q':-1,'A':5,'B':-3,'answer':[4,-3]},'提交值与当前系数不同'),
 ({'p':1,'q':1,'A':4,'B':-3,'answer':'4,-3'},'请提交'),
 ({'p':1,'q':1,'A':4,'B':-3,'answer':[4.0,-3]},'请提交'),
 ({'p':1,'q':1,'A':4,'B':-3,'answer':[True,-3]},'请提交'),
 ({'p':-2,'q':-2,'A':-8,'B':6,'answer':[-8,6]},'系数检查通过'),
 ({'p':2,'q':2,'A':8,'B':-6,'answer':[8,-6]},'系数检查通过')]:
    test('exp02',params,lambda s:s['checks']['4-2-C1'].startswith(state),'C1 '+state)
test('exp02',{'p':3,'q':1,'A':0,'B':0,'answer':None},lambda s:False,'参数越界拒绝',ValueError)
for eps in (.1,.001,.0001):
    test('exp05',{'eps':eps},lambda s:abs(s['right']+s['shift']-s['left'])<=2*eps+1e-12,'接续后两侧差由导数≤1独立控制为≤2eps')
for x0 in (1,-1,.5):
    for h in (.001,.00001):
        test('exp01',{'x0':x0,'h':h},lambda s:abs(s['quotient']-x0*math.exp(-x0*x0))<.002,'差商靠近独立复合求导所得 x exp(-x²)')
for degree in (0,1,2):
    test('exp07',{'degree':degree},lambda s:sp.simplify(sp.diff(s['primitive'],s['x'])-s['factor']*sp.exp(-s['x']**2))==0
      and sp.Poly(s['factor'],s['x']).LC()==-2,'构造因子符合独立乘积求导，最高项系数-2')
for terms in (1,3,6):
    for radius in (.5,3):
        coefficient=-sp.Rational(2**terms,math.prod(range(3,2*terms,2)))
        test('exp10',{'terms':terms,'radius':radius},lambda s:s['residual']==coefficient*s['x']**(2*terms),'残差由独立递推封闭系数确定，为唯一2N次项')
for target in ('gaussian','weighted'):
    test('exp11',{'target':target},lambda s:s['special'] is not None and s['special'].has(s['NonElementaryIntegral'])==(target=='gaussian'),
      '专门非初等类型只出现在高斯目标；含x的目标给出初等式')
with contextlib.redirect_stdout(io.StringIO()):exec(codes['completion'],ns)
text='\n'.join(c.source for c in n.cells if c.cell_type=='markdown')
import re
report={'date':'2026-12-07','experiments':6,'code_cells':len(codes),'cells':len(n.cells),'cases':tests,'all_passed':all(t['passed'] for t in tests),
        'python':sys.version.split()[0],'numpy':np.__version__,'sympy':sp.__version__,'matplotlib':matplotlib.__version__,
        'student_hanzi':len(re.findall('[\u4e00-\u9fff]',text)),
        'source_hashes':{cid:hashlib.sha256(src.encode()).hexdigest() for cid,src in codes.items()},
        'notebook_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'elapsed_seconds':round(time.time()-start,2)}
(unit/'制作材料/运行与改参测试.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('verified parameter cases',len(tests),flush=True)
