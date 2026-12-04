"""Assemble the seven-section source edition and keep its inventory in sync."""
from pathlib import Path
import json,re,sys,subprocess
from urllib.parse import urlsplit, unquote

root=Path(__file__).resolve().parent.parent
nbpath='notebook/N1-4_两个重要极限.ipynb'
cells=[]
sections=sorted((root/'源稿').glob('S[1-7]_*.md'))
assert len(sections)==7
for index,path in enumerate(sections,1):
    cells.append({'id':f's{index}','cell_type':'markdown','path':path.relative_to(root).as_posix()})
    if index==1:
        cells.append({'id':'setup','cell_type':'code','path':'源稿/准备.py','metadata':{'jupyter':{'source_hidden':True}}})
    cells.append({'id':f'e{index}','cell_type':'code','path':path.with_suffix('.py').relative_to(root).as_posix()})
    cells.append({'id':f'after{index}','cell_type':'markdown','path':f'源稿/讲解{index}.md'})
    cells.append({'id':f'a{index}','cell_type':'markdown','path':'源稿/作答.md'})
cells.append({'id':'completion','cell_type':'code','path':'源稿/完成.py'})
for index,path in enumerate(sorted((root/'源稿').glob('P[1-3]_*.md')),1):
    cells.extend([{'id':f'p{index}','cell_type':'markdown','path':path.relative_to(root).as_posix()},
                  {'id':f'pc{index}','cell_type':'code','path':path.with_suffix('.py').relative_to(root).as_posix()},
                  {'id':f'pa{index}','cell_type':'markdown','path':'源稿/作答.md'}])
cells.append({'id':'references','cell_type':'markdown','path':'源稿/参考文献.md'})
config={'mode':'sources','notebook':nbpath,'metadata':{
    'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
    'language_info':{'name':'python','version':'3.10'},'revision':'2026-12-04-seven-sections'},'cells':cells}
(root/'制作材料/构建配置.json').write_text(json.dumps(config,ensure_ascii=False,indent=2),encoding='utf-8')
subprocess.run([sys.executable,str(root/'制作材料/组装Notebook.py'),'--config',str(root/'制作材料/构建配置.json'),
                '--output',str(root/nbpath),'--overwrite'],check=True)

registry_path=root/'问题轨道/problems.json'
existing={p['问题 ID']:p for p in json.loads(registry_path.read_text(encoding='utf-8'))} if registry_path.exists() else {}
problems=[]
for entry in cells:
    if entry['cell_type']!='markdown' or entry['path']=='源稿/作答.md':continue
    text=(root/entry['path']).read_text(encoding='utf-8')
    ids=list(dict.fromkeys(re.findall(r'`((?:1-4-[A-Z]\d+)|(?:Q1-4-\d+))`',text)))
    title=next((line.lstrip('# ').strip() for line in text.splitlines() if line.startswith('##')),entry['id'])
    for pid in ids:
        if any(p['问题 ID']==pid for p in problems):continue
        if pid in existing:
            problems.append(existing[pid])
            continue
        problems.append({'问题 ID':pid,'轨道与级别':'③开放' if '-P' in pid else '②迁移' if '-C' in pid else '①复现',
                         '标题':title,'相关教材位置':nbpath+'#'+entry['id'],
                         '前置建议':'高中基础与此前正文，先运行 setup。',
                         '判分方式':'C1、C2、C3 的数值子任务自动核对；其余按本题折叠说明自查。',
                         '参考解法':nbpath+'#'+entry['id']+' 内折叠说明',
                         '资源':entry['path']+'；'+nbpath,
                         '来源与更新时间':'历史与研究原始文献见本题及参考文献；现代计算与反例为自编教学构造。2026-12-04。',
                         '状态':'在架','过程文档要求':'题后文字格记录预测与解释；有数值答案时填写对应 answer。'})
(root/'问题轨道/problems.json').write_text(json.dumps(problems,ensure_ascii=False,indent=2),encoding='utf-8')

resources=[]
for entry in cells:
    if entry['cell_type']!='markdown':continue
    text=(root/entry['path']).read_text(encoding='utf-8')
    for path in re.findall(r'\]\(([^)]+)\)',text):
        is_remote=path.startswith(('https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/',
                                   'https://chengqian212.github.io/xin-gaoshu-yuanliu/'))
        if not (path.startswith('../') or is_remote):continue
        resource_path=Path(unquote(urlsplit(path).path))
        suffix=resource_path.suffix
        if suffix not in ('.png','.html','.mp4'):continue
        if any(x['path']==path for x in resources):continue
        role=('entry_model' if 'H1_' in path else 'deep_model') if suffix=='.html' else 'genealogy' if '方法谱系' in path else None
        if suffix=='.png' and resource_path.stem=='方法谱系':role='genealogy'
        resource={'id':resource_path.stem,'type':{'.png':'image','.html':'interactive','.mp4':'video'}[suffix],
                  'storage':'url' if is_remote else 'file','path':path,'cell_id':entry['id'],'required':True,'status':'produced',
                  'purpose':'解释本部分提出的问题' if suffix=='.png' else '连续观察正文计算中的变化' if suffix=='.html' else '同时比较缩小与比值',
                  'origin':'original-mathematical-drawing' if suffix=='.png' else 'original-code',
                  'checks':{'functional':False,'frontend':False}}
        if role:resource['role']=role
        resources.append(resource)
experiments=[{'id':f'body-{i}','task_cells':[f's{i}'],'code_cells':[f'e{i}']} for i in range(1,8)]
manifest={'notebook':nbpath,'requirements':{'body_experiment_count':7,'interactive_count':3,'video_count':1,
             'user_override':'本轮明确要求正文七部分，每部分仅一个最关键代码实验，配二至三个 HTML；优先于通用九至十一个代码实验要求。'},
          'resources':resources,'components':{'opening':['s1'],'story':['s1','s2','s3','s4','s5','s6','s7'],
          'thought_experiment':[f's{i}' for i in range(1,8)],'prediction':['s1','s3','s4'],'core_calculation':['s4','s6'],
          'loophole':['after3','after5','after7'],'modern_comparison':['after2','after4','after5','after6'],
          'explanation':[f'after{i}' for i in range(1,8)],'completion':['completion'],'frontier_cards':['p1','p2','p3']},
          'learning_design':{'experiments':experiments,
           'steps':[{'id':f'part-{i}','cell_ids':[f's{i}',f'after{i}'],'experiment_ids':[f'body-{i}']} for i in range(1,8)]}}
(root/'素材清单.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('7 sections, 7 body experiments,',len(resources),'linked resources,',len(problems),'registered identifiers')
