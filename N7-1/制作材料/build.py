"""从独立UTF-8源稿原样组装；不执行教材代码。"""
from pathlib import Path
from urllib.parse import quote,unquote,urlparse
import re,json,nbformat as nb
ROOT=Path(__file__).resolve().parents[1]
PUBLISH_FILE=ROOT/'制作材料/GitHub发布配置.json'
PUBLISH=json.loads(PUBLISH_FILE.read_text(encoding='utf8')) if PUBLISH_FILE.exists() else {}
BASE=PUBLISH.get('notebook_filename',ROOT.name+'.ipynb').removesuffix('.ipynb')
def asset_url(path,typ):
    if not PUBLISH:return path
    base=PUBLISH['raw_base'] if typ=='image' else PUBLISH['pages_base']
    return base+quote(path.removeprefix('../'),safe='/')
def build():
    output_path=ROOT/'notebook'/(BASE+'.ipynb')
    previous={c.id:c for c in nb.read(output_path,as_version=4).cells} if output_path.exists() else {}
    text=(ROOT/'源稿/正文.md').read_text(encoding='utf8')
    code=(ROOT/'源稿/实验.py').read_text(encoding='utf8')
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',text+code)
    cp=re.split(r'^# %% (\w+)\s*$',code,flags=re.M)
    blocks={cp[i]:cp[i+1].strip() for i in range(1,len(cp),2)}
    chunks=re.split(r'<!-- (cell|code): ([\w-]+) -->',text)
    cells=[];config=[]
    for i in range(1,len(chunks),3):
        kind,cid,body=chunks[i:i+3]
        if kind=='cell':cell=nb.v4.new_markdown_cell(body.strip(),id=cid)
        else:
            assert not body.strip()
            cell=nb.v4.new_code_cell(blocks[cid],id=cid,metadata={'jupyter':{'source_hidden':True}} if cid=='setup' else {})
            prior=previous.get(cid)
            if prior and prior.cell_type=='code' and prior.source==cell.source:
                cell.outputs=prior.outputs
                cell.execution_count=prior.execution_count
        cells.append(cell)
        config.append({'cell_id':cid,'type':cell.cell_type,'source':'源稿/正文.md' if kind=='cell' else '源稿/实验.py','section':cid})
    book=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python','version':'3.12'},'title':'7-1 悬链线','revision':'2026-12-07-r4-github'})
    nb.write(book,ROOT/'notebook'/(BASE+'.ipynb'))
    (ROOT/'制作材料/构建配置.json').write_text(json.dumps({'mode':'source-files','notebook':f'notebook/{BASE}.ipynb','cells':config},ensure_ascii=False,indent=2),encoding='utf8')
    pictures={}
    for c in cells:
        if c.cell_type=='markdown':
            for link in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',c.source):
                f=unquote(urlparse(link).path.rsplit('/',1)[-1])
                assert (ROOT/'图示'/f).exists(),link
                pictures.setdefault(f,[]).append(c.id)
    resources=[{'id':f[:-4],'type':'image','storage':'file','path':'../图示/'+f,'cell_id':ids[0],'used_cells':ids,'required':True,'role':'genealogy' if 'genealogy' in f else 'question_image','status':'produced','checks':{'functional':False,'frontend':False},'evidence':''} for f,ids in pictures.items()]
    for id_,typ,cid,role,path in [('H7-1a','interactive','force-html','entry_model','../交互/H7-1a.html'),('H7-1b','interactive','conditions-html','deep_model','../交互/H7-1b.html'),('V7-1a','video','equation','visualization','../视频/V7-1a.mp4')]:
        resources.append({'id':id_,'type':typ,'storage':'file','path':path,'cell_id':cid,'required':True,'role':role,'status':'produced','checks':{'functional':False,'frontend':False},'evidence':''})
    definitions=[('EX02','task02','exp02'),('EX03','task03','exp03'),('EX04','task04','exp04'),('EX07','task07','exp07'),('EX09','task09','exp09'),('p1a','card-p1','p1a'),('p1b','p1-step2','p1b'),('p2a','card-p2','p2a'),('p2b','p2-step2','p2b'),('p3a','card-p3','p3a'),('p3b','p3-step2','p3b')]
    exps=[{'id':id_,'task_cells':[task],'code_cells':[code]} for id_,task,code in definitions]
    groups=[['opening','act1','task02','explain02'],['act2','task03','explain03','equation','force-html'],['act3','task04','explain04','division'],['act4','task07','explain07','conditions-html'],['act5','task09','explain09','review']]
    steps=[{'id':f'part{i+1}','cell_ids':group,'experiment_ids':[definitions[i][0]]} for i,group in enumerate(groups)]
    components={'opening':['opening'],'story':['act1'],'thought_experiment':['act1','act2','act3','act4','act5'],'prediction':['task02','force-html','conditions-html'],'core_calculation':['task02','task09'],'loophole':['task04','division'],'modern_comparison':['equation','act4'],'explanation':['explain04','explain07','explain09','review'],'completion':['completion-title'],'frontier_cards':['card-p1','card-p2','card-p3']}
    manifest={'notebook':f'notebook/{BASE}.ipynb','requirements':{'video_count':1},'components':components,'learning_design':{'experiments':exps,'steps':steps},'resources':resources}
    if PUBLISH:
        manifest['resource_mode']='github'
        for resource in resources:
            local=resource['path'];remote=asset_url(local,resource['type'])
            resource.update(local_path=local,path=remote,url=remote,storage='remote')
    (ROOT/'素材清单.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
    fields=['问题 ID','轨道与级别','标题','相关教材位置','前置建议','判分方式','参考解法','资源','来源与更新时间','状态','过程文档要求']
    problems=[];seen=set()
    answers={'act1':'explain02','act2':'explain03','act3':'act3','act4':'explain07','act5':'explain09','task02':'explain02','task04':'explain04','task09':'explain09','force-html':'force-html','conditions-html':'conditions-html','card-p1':'p1-close','card-p2':'p2-close','card-p3':'p3-close'}
    for cell in cells:
        if cell.cell_type!='markdown':continue
        for pid in dict.fromkeys(re.findall(r'(?<![\w-])7-1-[EYCJQGP]\d+(?!\d)',cell.source)):
            if pid in seen:continue
            seen.add(pid)
            vals=[pid,'③开放' if '-P' in pid else '②迁移',next((l.lstrip('# ') for l in cell.source.splitlines() if pid in l),pid),f'notebook/{BASE}.ipynb#{cell.id}','高中代数及本节前文','C1容差0.6，C3容差1e-5；其余按折叠解释自查',f'notebook/{BASE}.ipynb#{answers.get(cell.id,cell.id)}','本题PNG、Notebook或就近交互链接','历史/研究依据见H1至H3、R1至R3；2026-12-07','在架','']
            problems.append(dict(zip(fields,vals)))
    legacy={'Q7-1-01':'task02','Q7-1-02':'act2','Q7-1-03':'division','Q7-1-04':'act4','Q7-1-05':'task09','Q7-1-06':'review','Q7-1-07':'card-p1'}
    for pid,cid in legacy.items():
        vals=[pid,'②迁移','原版问题的保留或合并',f'notebook/{BASE}.ipynb#{cid}','本节前文','见该处自查说明','该处正文与折叠解释','Notebook及就近资源','教材单元原版；2026-12-07修订','在架','']
        problems.append(dict(zip(fields,vals)))
    (ROOT/'问题轨道/problems.json').write_text(json.dumps(problems,ensure_ascii=False,indent=2),encoding='utf8')
    if PUBLISH:
        for problem in problems:
            cid=problem['相关教材位置'].split('#')[-1]
            related=[r['path'] for r in resources if cid==r['cell_id'] or cid in r.get('used_cells',[])]
            problem['资源']='；'.join(related) if related else '见Notebook本题及就近GitHub素材链接'
        (ROOT/'问题轨道/problems.json').write_text(json.dumps(problems,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps({'cells':len(cells),'body_experiments':5,'frontier_experiments':6,'images':len(pictures)}))
if __name__=='__main__':build()
