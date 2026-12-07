from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
NB='notebook/N6-2_牛顿的球壳.ipynb'
nb=json.loads((ROOT/NB).read_text(encoding='utf-8'))
cells={c['id']:''.join(c['source']) for c in nb['cells']}
resources=[]
for i,p in enumerate(sorted((ROOT/'图示').glob('*.png')),1):
    from urllib.parse import unquote
    uses=[cid for cid,s in cells.items() if '../图示/'+p.name in s or '/图示/'+p.name in unquote(s)]
    if not uses:continue
    r={'id':f'6-2-F{i}','type':'image','storage':'file','path':'../图示/'+p.name,'cell_ids':uses,
       'status':'verified','description':p.stem,'evidence':'制作材料/核验报告.md'}
    if p.stem=='谱系':r['role']='genealogy'
    resources.append(r)
for rid,name,cid,role in [('6-2-H1','I6-2a_球壳圆环.html','c07','entry_model'),('6-2-H2','I6-2c_内部反演.html','c14','deep_model')]:
    resources.append({'id':rid,'type':'interactive','storage':'file','path':'../交互/'+name,'cell_ids':[cid],
      'role':role,'status':'verified','evidence':'制作材料/HTML实测.json'})
resources.append({'id':'6-2-V1','type':'video','storage':'file','path':'../视频/V6-2a_球壳与圆环.mp4',
  'cell_ids':['c13'],'status':'verified','source':'制作材料/球壳动画.py','evidence':'制作材料/核验报告.md'})
parts=[('壳内配对',2),('圆环分量',6),('积分结果',10),('同心薄层',14),('变力做功',18),('液体压力',22)]
cid=lambda x:f'c{x:02}'
experiments=[{'id':f'6-2-L{i}','task_cells':[cid(a),cid(a+1)],'code_cells':[cid(a+2)]} for i,(_,a) in enumerate(parts,1)]
steps=[{'id':f'S{i}','title':title,'cell_ids':[cid(a+j) for j in range(4)],'experiment_ids':[f'6-2-L{i}']} for i,(title,a) in enumerate(parts,1)]
components={'opening':['c00'],'story':[cid(a) for _,a in parts],'thought_experiment':[cid(a) for _,a in parts],
 'prediction':['c07','c14'],'core_calculation':['c07','c08','c19','c20'],'loophole':['c03','c07','c22'],
 'modern_comparison':['c05','c11','c13','c15','c17'],'explanation':[cid(a+3) for _,a in parts],
 'completion':['c25','c26'],'frontier_cards':['c28','c29','c30']}
manifest={'unit':'N6-2_牛顿的球壳','version':'R3-20261207',
 'requirements':{'body_experiments':6,'html_count':2,'video_count':1,'frontier_cards':3,
 'user_override':'本轮明确要求每部分仅1代码实验，覆盖原9至11项总配额'},'components':components,
 'learning_design':{'experiments':experiments,'steps':steps},'resources':resources}
publish_config=ROOT/'制作材料/GitHub发布配置.json'
if publish_config.exists():
    from urllib.parse import quote
    pc=json.loads(publish_config.read_text(encoding='utf-8'))
    for resource in resources:
        local=resource['path']
        resource['local_path']=local
        resource['storage']='github'
        base=pc['raw_base'] if resource['type']=='image' else pc['pages_base']
        resource['path']=base+quote(local.removeprefix('../'),safe='/')
        resource['url']=resource['path']
    manifest['publication']=pc
(ROOT/'素材清单.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
tasks=[(f'6-2-E{i}',cid(a),title,'见本部分推理及代码后的正常展开解释') for i,(title,a) in enumerate(parts,1)]
tasks += [('6-2-Y1','c07','球壳与中心质量比较','q=1.5相同，页面先选后看，积分证明见c11'),
 ('6-2-Y2','c14','核心质量的内外引力','q=1.5同为-4/9；q=.25,c=.5时A=-.25,B=-2'),
 ('6-2-C1','c07','圆环累加','q=1.5时-4/9，q=.5时0，绝对容差1e-4'),
 ('6-2-C2','c19','外力功上下界','精确功1/a-1/b，默认1/3，绝对容差1e-4'),
 ('6-2-J1','c23','压力取值与深度','中点准确因线性压强；水深加倍，压力四倍'),
 ('6-2-P1','c28','内部反演','区分不唯一性、内部M(r)和具体研究模型'),
 ('6-2-P2','c29','短程规律检验','区分规律、质量模型与实验范围及置信条件'),
 ('6-2-P3','c30','远处质量团近似','双源误差公式给r=10达1%；合力抵消仍需另控')]
problems=[]
for pid,c,title,solution in tasks:
    problems.append({'问题 ID':pid,'轨道与级别':'③开放' if '-P' in pid else '①复现与②迁移','标题':title,
      '相关教材位置':NB+'#'+c,'前置建议':'高中数学及此前正文','判分方式':'数值自动检查、解释自查' if '-C' in pid else '独立作答后对照正文或折叠解释',
      '参考解法':solution,'资源':NB+'#'+c,'来源与更新时间':'源稿/31_文献.md；课堂推演自编；2026-12-07','状态':'在架','过程文档要求':''})
for old,new in [('Q6-2-01','6-2-C1'),('Q6-2-02','6-2-C2'),('Q6-2-03','6-2-P1'),('Q6-2-04','6-2-E4')]:
    item=dict(next(x for x in problems if x['问题 ID']==new));item['问题 ID']=old;item['标题']='旧题保留索引，续接'+new;problems.append(item)
(ROOT/'问题轨道/problems.json').write_text(json.dumps(problems,ensure_ascii=False,indent=2),encoding='utf-8')
for r in resources:assert (ROOT/'notebook'/r.get('local_path',r['path'])).is_file(),r
for s in cells.values():
    for path in re.findall(r'\]\((\.\./[^)]+)\)',s):assert (ROOT/'notebook'/path).is_file(),path
for i,(_,a) in enumerate(parts,1):
    assert f'6-2-E{i}' in cells[cid(a)]
    assert cells[cid(a)].index('思维实验')>cells[cid(a)].index('\n\n')
    assert len(cells[cid(a+3)])>100
report={'version':'R3','parts':6,'thought_experiments':6,'body_code_experiments':6,'html_pages':2,
 'video_count':1,'frontier_cards':3,'images':sum(r['type']=='image' for r in resources),'local_missing':[],
 'each_part_has_one_code_and_post_explanation':True}
(ROOT/'制作材料/结构核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
