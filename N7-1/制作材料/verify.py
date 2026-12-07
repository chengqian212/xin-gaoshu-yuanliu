"""从头运行及本轮题面改参核验。使用装有NumPy、Matplotlib、nbclient的项目内核。"""
from pathlib import Path
import ast,contextlib,io,json,re,os,warnings,time
import nbformat
from nbclient import NotebookClient
R=Path(__file__).resolve().parents[1]
def run():
    config_file=R/'制作材料/GitHub发布配置.json'
    publish=json.loads(config_file.read_text(encoding='utf8')) if config_file.exists() else {}
    path=R/'notebook'/publish.get('notebook_filename',R.name+'.ipynb')
    n=nbformat.read(path,as_version=4)
    start=time.time()
    NotebookClient(n,timeout=120,startup_timeout=40,kernel_name='calculus-origins',resources={'metadata':{'path':str(path.parent)}}).execute()
    errors=[o for c in n.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error']
    assert not errors
    nbformat.write(n,path)
    parts=re.split(r'^# %% (\w+)\s*$',(R/'源稿/实验.py').read_text(encoding='utf8'),flags=re.M)
    b={parts[i]:parts[i+1].strip() for i in range(1,len(parts),2)}
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    scope={}
    with contextlib.redirect_stdout(io.StringIO()):exec(b['setup'],scope)
    def execute(name,changes):
        tree=ast.parse(b[name]);pending=dict(changes)
        for node in tree.body:
            if isinstance(node,ast.Assign):
                targets=[node.targets[0]] if isinstance(node.targets[0],ast.Name) else node.targets[0].elts if isinstance(node.targets[0],ast.Tuple) else []
                if isinstance(node.value,(ast.Tuple,ast.List)) and len(targets)>1:
                    for k,t in enumerate(targets):
                        if t.id in pending:node.value.elts[k]=ast.parse(repr(pending.pop(t.id)),mode='eval').body
                elif len(targets)==1 and targets[0].id in pending:node.value=ast.parse(repr(pending.pop(targets[0].id)),mode='eval').body
        assert not pending,pending
        with contextlib.redirect_stdout(io.StringIO()),warnings.catch_warnings():
            warnings.simplefilter('ignore');exec(compile(ast.fix_missing_locations(tree),name,'exec'),scope)
        plt.close('all')
        if name=='exp02':assert all(row[1]<=row[2]+1e-13 for row in scope['rows'])
        if name=='exp03':assert scope['rows'][-1][1]>scope['x_end']
        if name=='exp04':assert max(abs(scope['R_chain']))<1e-12 and min(scope['R_parabola'])<0
        if name=='exp07':assert all(row[2]==scope['length'](scope['a0'],scope['D']) for row in scope['rows'])
    cases=[('exp02',{'r':.5}),('exp02',{'a':1.,'r':1.5}),('exp03',{'x_end':1.}),('exp03',{'x_end':3.}),('exp04',{'x_max':.2}),('exp04',{'a':1.}),('exp07',{'w_values':[2.,3.,6.]}),('exp09',{'y1':1.}),('exp09',{'y1':3.}),('p1a',{'wall_interval':(.5,1.)}),('p1b',{'n':12}),('p1b',{'n':24}),('p2a',{'true_a':12.,'noise':.005}),('p2a',{'true_a':12.,'noise':.01}),('p2b',{'a_values':[1.,4.,8.,16.]}),('p3a',{'A':.01}),('p3b',{'beta':.03}),('p3b',{'beta':.15})]
    for name,changes in cases:execute(name,changes)
    for answer,status in [(None,'未作答'),('x','输入无效'),(False,'输入无效'),(0,'需要再核对'),(16,'数据通过')]:
        execute('exp02',{'prediction_ratio':answer});assert scope['checks']['7-1-C1']['状态']==status
    import math
    for y1,answer,status in [(2,None,'未作答'),(2,0,'需要再核对'),(2,3*math.e,'数据通过'),(3,3*math.e,'需要再核对'),(3,4*math.e,'数据通过')]:
        execute('exp09',{'y1':y1,'answer_y_e':answer});assert scope['checks']['7-1-C3']['状态']==status
    # 独立代数/高精度核对，避免只相信待测图形。
    import mpmath as mp
    mp.mp.dps=50
    for aa in [1,2,4]:
        for xx in [.2,1,2]:
            p=mp.sinh(mp.mpf(xx)/aa);assert abs(mp.cosh(mp.mpf(xx)/aa)**2-p*p-1)<mp.mpf('1e-45')
    execute('p1b',{});assert scope['sample_margin']>=scope['required']>scope['exact_margin']
    source='\n'.join(c.source for c in n.cells if c.cell_type=='markdown')
    for link in re.findall(r'\]\((\.\./[^)]+)\)',source):assert (path.parent/link).exists(),link
    manifest=json.loads((R/'素材清单.json').read_text(encoding='utf8'))
    for resource in manifest['resources']:
        local=resource.get('local_path',resource['path'])
        assert (path.parent/local).exists(),local
    assert len(manifest['learning_design']['steps'])==5
    assert all(len(s['experiment_ids'])==1 for s in manifest['learning_design']['steps'])
    assert len([r for r in manifest['resources'] if r['type']=='interactive'])==2
    assert len([r for r in manifest['resources'] if r['type']=='video'])==1
    assert all('🧠 思维实验' in next(c.source for c in n.cells if c.id=='act'+str(k)) for k in range(1,6))
    data={'version':publish.get('version','2026-12-07-r3'),'code_cells':len([c for c in n.cells if c.cell_type=='code']),'plot_outputs':sum('image/png' in o.get('data',{}) for c in n.cells if c.cell_type=='code' for o in c.outputs),'body_experiments':5,'frontier_experiments':6,'parameter_and_answer_runs':len(cases)+11,'errors':errors,'links_passed':True,'user_contract_passed':True,'elapsed_seconds':round(time.time()-start,2)}
    (R/'制作材料/运行验收.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))
if __name__=='__main__':run()
