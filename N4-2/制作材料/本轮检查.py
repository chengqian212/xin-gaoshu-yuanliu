"""按2026-12-07用户明确范围核验，保留项目默认检查原始结果。"""
from pathlib import Path
import json, hashlib, re
import 结构检查器 as checker
root=Path(__file__).resolve().parent.parent
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
if read(root/'素材清单.json').get('delivery',{}).get('mode')=='github':
    import 发布核验
    raise SystemExit(发布核验.run())
raw=checker.check(str(root),'final')
quota='正文独立代码实验须为9—11个: 6'
errors=[e for e in raw['errors'] if not e.startswith(quota)]
m=read(root/'素材清单.json');n=read(root/m['notebook'])
cells={c['id']:''.join(c['source']) for c in n['cells']}
design=m['learning_design'];override=m['task_override']
assert override['date']=='2026-12-07' and override['body_experiments']==6
assert len(design['experiments'])==len(design['steps'])==6
for step,exp in zip(design['steps'],design['experiments'],strict=True):
    assert step['experiment_ids']==[exp['id']] and len(exp['code_cells'])==1
    text=cells[step['cell_ids'][0]]
    assert text.index('思维实验')>100 and '![' in text[:text.index('思维实验')]
    assert len(cells[step['cell_ids'][1]])>100
cfg=read(root/'制作材料/构建配置.json')
for entry in cfg['cells']:assert cells[entry['id']]==(root/entry['path']).read_text(encoding='utf-8')
tested=read(root/'制作材料/运行与改参测试.json')
for cid,sha in tested['source_hashes'].items():assert hashlib.sha256(cells[cid].encode()).hexdigest()==sha
assert all(case['passed'] for case in tested['cases'])
out={'date':'2026-12-07','default_check':raw,'explicit_user_override':override,
 'body_experiments':6,'sections_with_intro_thought_image_and_post_explanation':6,
 'parameter_cases_passed':len(tested['cases']),'source_notebook_consistency':True,
 'errors':errors,'status':'passed' if not errors else 'failed',
 'scope':'结构、已测试代码身份与任务数量核验；教学、来源及前端结论见单元记录和真实核验记录。'}
(root/'制作材料/本轮验收.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
