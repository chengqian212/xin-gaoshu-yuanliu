from pathlib import Path
import ast,json,math,io,contextlib
from fractions import Fraction
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
ns={}
exec(compile((ROOT/'源稿/setup.py').read_text(encoding='utf-8'),'setup','exec'),ns)
plt.show=lambda *a,**k:plt.close('all')
results=[]
def run(cid,params,test,expected_error=False):
    tree=ast.parse((ROOT/f'源稿/{cid}.py').read_text(encoding='utf-8'))
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in params:
            node.value=ast.parse(repr(params[node.targets[0].id]),mode='eval').body
    ast.fix_missing_locations(tree)
    tables=[]
    ns['table']=lambda headers,rows:tables.append((headers,list(rows)))
    output=io.StringIO()
    try:
        with contextlib.redirect_stdout(output):exec(compile(tree,cid,'exec'),ns)
        assert not expected_error,'非法参数未被拒绝'
    except ValueError:
        if not expected_error:raise
    if not expected_error:test(ns,tables)
    results.append({'cell':cid,'parameters':params,'status':'passed','expected_error':expected_error,'tables':tables,'feedback':output.getvalue()})
def eq(a,b):assert math.isclose(float(a),float(b),abs_tol=1e-10,rel_tol=1e-10),(a,b)
def status(want):
    return lambda n,t:None if n['checks']['5-1-C1'].startswith(want) else (_ for _ in ()).throw(AssertionError(n['checks']))
for eps,budget,answer,want in [(.001,8,None,'未作答'),(.001,8,6,'已通过'),(.001,8,7,'请再'),(.001,5,0,'已通过'),
(.001,5,5,'请再'),(.00048828125,8,6,'请再'),(.00048828125,8,7,'已通过'),(.00048828125+1e-12,8,6,'已通过'),
(.00048828125-1e-12,8,7,'已通过'),(.001,8,'6','请输入'),(.001,8,True,'请输入'),(.001,8,-1,'请输入')]:
    run('exp03',{'eps':eps,'budget':budget,'answer_round':answer},status(want))
for base in [6,8,12]:
    def circle(n,t):
        for count,lo,hi,gap in t[0][1]:
            assert lo<math.pi<hi
            eq(gap,hi-lo)
    run('exp04',{'base':base},circle)
for shift in [1,-1.5,2]:run('exp05',{'shift':shift},lambda n,t:[eq(row[3],2) for row in t[0][1]])
for count in [4,10,40]:
    run('exp06',{'n':count},lambda n,t,count=count:(eq(t[0][1][0][1],Fraction((count-1)*(2*count-1),6*count**2)),
        eq(t[0][1][2][1],Fraction((count+1)*(2*count+1),6*count**2)),eq(n['upper']-n['lower'],Fraction(1,count))))
for m in [8,32,128]:
    run('exp07',{'m':m},lambda n,t,m=m:(eq(t[0][1][0][3],Fraction(1,m+1)),eq(t[0][1][1][3],Fraction(3,8)+Fraction(1,8*m)),eq(t[0][1][1][2],.5)))
for count in [8,100,1000]:run('exp10',{'n':count},lambda n,t:(eq(t[0][1][0][1],1),eq(t[0][1][0][2],0),eq(t[0][1][0][3],1)))
for end in [1,.75]:
    for count in [40,80]:
        def motion(n,t,end=end,count=count):
            a,b=t[0][1][0];eq(a,end**2-end)
            assert abs(b-(.25+(end-.5)**2)) <= (end/count)**2+1e-12
        run('exp11',{'end':end,'n':count},motion)
for c in [.5,.37,.8]:run('exp13',{'c':c},lambda n,t,c=c:(eq(t[0][1][0][1],Fraction(1,3)),eq(t[0][1][1][1],1-c)))
for count in [32,128]:
    for seed in [2026,7]:
        run('frontier-code',{'n':count,'seed':seed},lambda n,t:None if all(0<=row[1]<=200 and math.isfinite(row[2]) and 0<=row[2]<=1 for row in t[0][1]) else (_ for _ in ()).throw(AssertionError()))
for cid,params in [('exp03',{'budget':0}),('exp04',{'base':2}),('exp05',{'shift':3}),('exp06',{'n':True}),('exp07',{'m':1}),('exp10',{'n':2001}),('exp11',{'end':.3}),('exp13',{'c':1})]:
    run(cid,params,lambda n,t:None,expected_error=True)
sequence=[ns['check_round'](a,e,8) for a,e in [(None,.001),(6,.001),(6,.00048828125),(7,.00048828125)]]
assert sequence[0]=='未作答' and sequence[1]=='已通过' and sequence[2].startswith('请再') and sequence[3]=='已通过'
report={'status':'passed','case_count':len(results),'cases':results,'state_sequence':sequence,
 'scope':'当前8正文实验和P3选读实验；覆盖题面全部指定改参及C1空白、非法、非最优、预算无解、严格阈值、改参后失效。期望以分数公式与独立几何关系核算。'}
(ROOT/'制作材料/改参核验_r5.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='cases'},ensure_ascii=False))
