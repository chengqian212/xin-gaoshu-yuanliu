"""R2仅对六个正文实验及复用的前沿计算做参数与作答核验。"""
from pathlib import Path
import ast,contextlib,io,json,math,re
import matplotlib
matplotlib.use('Agg')
from scipy.integrate import quad
ROOT=Path(__file__).resolve().parents[1]
ns={}
exec((ROOT/'源稿/01_准备.py').read_text(encoding='utf8'),ns)
ns['plt'].show=lambda:ns['plt'].close('all')
ns['table']=lambda rows:None
results=[]
def run(prefix,**overrides):
    path=next((ROOT/'源稿').glob(prefix+'_*.py'))
    tree=ast.parse(path.read_text(encoding='utf8'));body=[];used=set()
    for statement in tree.body:
        body.append(statement)
        if isinstance(statement,ast.Assign):
            names={n.id for target in statement.targets for n in ast.walk(target) if isinstance(n,ast.Name)}
            for key in names&overrides.keys():
                body.extend(ast.parse(key+'='+repr(overrides[key])).body);used.add(key)
    assert used==overrides.keys(),(prefix,used,overrides)
    tree.body=body;ast.fix_missing_locations(tree)
    captured=io.StringIO()
    with contextlib.redirect_stdout(captured):exec(compile(tree,str(path),'exec'),ns)
    ns['_stdout']=captured.getvalue()
    results.append({'代码':path.name,'改参':overrides,'结果':'通过'})
    return ns

for r,d in [(.3,.8),(.3,1.8),(.1,.1),(.9,1.8)]:
    z=run('03',r=r,d=d)
    assert all(z['times']>0)
    if (r,d)==(.3,.8):
        assert z['lengths'].sum()>z['straight_length'] and z['times'].sum()<z['straight_time']
        assert math.isclose(z['times'].sum(),.7354585358,abs_tol=1e-9)
    if (r,d)==(.3,1.8):assert z['times'].sum()>z['straight_time']
for v2 in [.5,1.,2.,3.]:
    z=run('08',v2=v2)
    assert abs(z['dF'](z['q_best']))<1e-11
    assert z['F'](z['q_best'])<=z['F'](z['q_same'])+1e-12
    assert (z['q_best']<z['q_same']) if v2>1 else (z['q_best']>z['q_same']) if v2<1 else math.isclose(z['q_best'],z['q_same'],abs_tol=1e-11)
for angle in [math.pi/2,math.pi]:
    times=[]
    for a in [.5,1.]:
        z=run('11',a=a,theta_B=angle)
        times.append(z['T_c'])
        integrand=lambda th:math.hypot(a*2*math.sin(th/2)**2,a*math.sin(th))/math.sqrt(4*9.8*a*math.sin(th/2)**2)
        numerical=quad(integrand,1e-6,angle)[0]+1e-6*math.sqrt(a/9.8)
        assert abs(numerical-z['T_c'])<1e-11
        assert z['L_c']>z['L_s'] and z['T_c']<z['T_s']
    assert math.isclose(times[1]/times[0],math.sqrt(2))
for time in [1.,3.,6.]:
    for fraction in [.5,.95,.99]:
        z=run('18',observation_time=time,fraction=fraction)
        assert z['rows'][0]['观察时刻速度_m_s']>z['rows'][1]['观察时刻速度_m_s']
        assert z['rows'][0]['达到所选比例时间_s']>z['rows'][1]['达到所选比例时间_s']
for c in [0.,.15,.3]:
    for v0 in [0.,8.]:
        z=run('21',c=c,v0=v0)
        assert min(z['mixed'])>=0
        assert max(z['mixed']-z['linear'])<=1e-12
        assert z['mixed'][0]==v0
        h=1e-5;value=float(z['coast_speed'](2,.4,c,v0))
        derivative=float(z['coast_speed'](2+h,.4,c,v0)-z['coast_speed'](2-h,.4,c,v0))/(2*h)
        assert abs(derivative+.4*value+c*value**2)<1e-7
for v0 in [0.,20.]:
    errors=[]
    for n in [10,80]:
        z=run('26',n=n,v0=v0,offsets=[0.,5.])
        assert z['displacement'][0]==0
        errors.append(abs(z['displacement'][-1]-float(z['fall_position'](4,.5,9.8,v0))))
    assert errors[1]<errors[0]/60
run('26',b=1.,offsets=[3.,9.])
for mu in [.2,.6,1.]:
    for curvature in [0.,.35]:
        z=run('30',mu=mu,curvature=curvature)
        assert z['rows'][1]['能从静止起动']==(mu<1)
        assert min(z['w_without']-z['w_with'])>=-1e-12
run('30',samples=800)
for Amax in [2.999,3.,3.001]:
    z=run('32',V_values=[6.],Amax=Amax)
    assert abs(z['distance_at'](z['arrival'])-10)<1e-12
    assert (z['b']*6<=Amax)==(Amax>=3)
for interval in [(.45,.55),(.49,.51)]:
    z=run('34',b_interval=interval)
    assert min(z['upper']-z['lower'])>=-1e-12
    assert math.isclose(z['rows'][0]['梯形共同误差界_m']/z['rows'][1]['梯形共同误差界_m'],100)

def state(prefix,answer,**overrides):
    ns['checks']={};run(prefix,answer=answer,**overrides)
    return next(iter(ns['checks'].values()))['state']
for prefix,good,bad in [('11','sqrt2','two'),('18','both','conflict'),('21','reciprocal','separate')]:
    assert state(prefix,None)=='未作答'
    assert state(prefix,good)=='已通过'
    assert state(prefix,bad)!='已通过'
    assert state(prefix,True)!='已通过'
assert state('21','separate',v0=0.)=='已通过'
ns['checks']={};run('11',answer='sqrt2');run('11',answer='sqrt2',a=1.)
assert ns['checks']['7-2-C1']['state']=='参数已变，需重新作答'
run('11',answer=None,a=1.);run('11',answer='sqrt2',a=1.)
assert ns['checks']['7-2-C1']['state']=='已通过'
ns['checks']={}
run('11',answer='sqrt2');run('18',answer='both');run('21',answer='reciprocal');run('37')
assert '已通过 3/3，未作答 0/3' in ns['_stdout']
for prefix,changes in [('03',{'r':0}),('08',{'v2':0}),('11',{'a':0}),('18',{'fraction':1}),('21',{'v0':-1}),('26',{'n':1})]:
    try:run(prefix,**changes)
    except ValueError:pass
    else:raise AssertionError((prefix,'无效参数未拒绝'))
parts=['02','07','10','15','20','25']
for index,prefix in enumerate(parts,1):
    path=next((ROOT/'源稿').glob(prefix+'_*.md'));text=path.read_text(encoding='utf8')
    before=text.split('### 🧠 思维实验')[0]
    assert len(re.findall('[\u4e00-\u9fff]',before))>=35
    assert f'`7-2-E{index}`' in text
for prefix in ['04','09','14','19','24','27']:
    text=next((ROOT/'源稿').glob(prefix+'_*.md')).read_text(encoding='utf8')
    assert len(re.findall('[\u4e00-\u9fff]',text.split('<details>')[0]))>=45
report={'版本':'R2','代码运行次数':len(results),'全部断言':'通过','覆盖':'六个关键实验、三张前沿计算、三道核心作答、六段背景与实验后解释','记录':results}
(ROOT/'制作材料/改参实测结果.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('R2断言全部通过，代码运行次数',len(results))
