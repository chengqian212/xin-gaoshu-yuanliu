"""登记r3当前逐格源稿；只组装索引，不拼接教材正文。"""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
pc=ROOT/'制作材料/GitHub发布配置.json'
publication=json.loads(pc.read_text(encoding='utf-8')) if pc.exists() else None
def save(path,obj):
 if publication and path=='素材清单.json':obj['publication']=publication
 if publication and path=='问题轨道/problems.json':
  for item in obj:
   cid=item['相关教材位置'].split('#')[-1]
   item['相关教材位置']=publication['notebook_url']+'#'+cid
   item['资源']=publication['resource_urls'].get(item['资源'],publication['reader_url']+'#cell-id='+cid)
   item['来源与更新时间']='本单元方程与教学推导；历史和前沿依据见Notebook参考文献，2026-12-07'
 (ROOT/path).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
mapping={'00_opening':'opening','01_prepare':'prepare','02_s1':'model','05_s2':'free-solution',
 '08_s3':'damping','11_s4':'forcing','14_s5':'damped-forcing','17_s6':'bridge',
 '36_frontier_heading':'frontier-heading','37_p1':'frontier','46_references':'references'}
entries=[]
for p in sorted((ROOT/'源稿').iterdir()):
 if p.suffix not in ['.py','.md']:continue
 cid=mapping.get(p.stem,p.stem.replace('_','-'))
 entries.append({'id':cid,'cell_type':'code' if p.suffix=='.py' else 'markdown','path':p.relative_to(ROOT).as_posix(),
  'metadata':{'jupyter':{'source_hidden':True}} if cid=='prepare' else {}})
config={'mode':'sources','notebook':'notebook/N7-3_振动与共振.ipynb',
 'metadata':{'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},
 'language_info':{'name':'python','version':'3.12'},'gaoshu_yuanliu':{'unit':'7-3','title':'振动与共振','revision':'r4-2026-12-07','source_mode':'sources'}},'cells':entries}
if publication:config['metadata']['gaoshu_yuanliu']['revision']=publication['version']
save('制作材料/构建配置.json',config)
sources={e['id']:(ROOT/e['path']).read_text(encoding='utf-8') for e in entries}
tasks=['model','free-solution','damping','forcing','damped-forcing','bridge']
codes=['03-x1','06-x2','09-x3','12-x4','15-x5','18-x6']
afters=['04-s1-after','07-s2-after','10-s3-after','13-s4-after','16-s5-after','19-s6-after']
experiments=[{'id':f'X{j+1:02}','task_cells':[t],'code_cells':[c]} for j,(t,c) in enumerate(zip(tasks,codes))]
resources=[]
paths=sorted({x for s in sources.values() for x in re.findall(r'\.\./(?:图示|视频|交互|游戏)/[^)\s]+',s)})
if publication:paths=sorted('../'+path for path,url in publication['resource_urls'].items() if any(url in s for s in sources.values()))
roles={'H1_阻尼与返回.html':'entry_model','H2_同频与近频.html':'deep_model','F_genealogy.png':'genealogy'}
for i,path in enumerate(paths):
 local=ROOT/'notebook'/path;assert local.is_file(),path
 kind='image' if local.suffix=='.png' else 'video' if local.suffix=='.webm' else 'game' if '游戏/' in path else 'interactive'
 reference=publication['resource_urls'][path.removeprefix('../')] if publication else path
 loc=[cid for cid,s in sources.items() if reference in s]
 r={'id':f'7-3-R{i+1:02}','type':kind,'required':True,'storage':'file','path':path,'cell_id':loc[0],'cell_ids':loc,
 'status':'produced','checks':{'functional':False,'frontend':False},'problem_ids':[],
 'purpose':'解释本处问题或支持先预测后检验','evidence':'r3对应与操作待复核'}
 if local.name in roles:r['role']=roles[local.name]
 if publication:r.update(local_path=path,storage='github',path=reference,url=reference)
 resources.append(r)
components={'opening':['opening'],'story':['opening','bridge'],'thought_experiment':tasks,'prediction':['damping','forcing','damped-forcing'],
 'core_calculation':['forcing','damped-forcing'],'loophole':['damping','10-s3-after'],
 'modern_comparison':afters,'explanation':afters,'completion':['20-completion','21-summary'],
 'frontier_cards':['frontier','38-p2','41-p3']}
steps=[{'id':f'S{i+1}','cell_ids':(['opening'] if i==0 else [])+[t,a],'experiment_ids':[f'X{i+1:02}']} for i,(t,a) in enumerate(zip(tasks,afters))]
save('素材清单.json',{'notebook':config['notebook'],'requirements':{'video_count':1},'components':components,
 'learning_design':{'experiments':experiments,'steps':steps},'resources':resources,
 'user_override':{'date':'2026-12-07','body_code_experiments':6,'reason':'用户最新要求原版六部分每部分只留一个关键代码实验，覆盖默认9至11项数量要求；HTML恢复3页，视频1个。'}})
fields=['问题 ID','轨道与级别','标题','相关教材位置','前置建议','判分方式','参考解法','资源','来源与更新时间','状态','过程文档要求']
problems=[]
def problem(pid,cid,title,method,answer,resource='本部分代码与折叠提示'):
 assert pid in sources[cid],(pid,cid)
 values=[pid,'③开放' if '-P' in pid else '②迁移',title,f"{config['notebook']}#{cid}",'高中代数、三角函数与本节已解释知识',method,answer,resource,'原版知识线与本节推导；原文来源见单元记录S1至S6，2026-12-07','在架','']
 problems.append(dict(zip(fields,values)))
titles=['零力与过中心','构造相同位置的不同运动','过阻尼是否绝不越过','有限记录能否确定同频','阻尼与位移峰位置','构造辨认供能的初始状态']
for i,t in enumerate(tasks):problem(f'7-3-E{i+1}',t,titles[i],'不使用工具先判断，按本部分三层提示自查','各部分代码后的提示3与可见解释')
problem('Q7-3a','free-solution','初始速度与刚度对周期的不同作用','数值核对，绝对容差0.001秒；解释自查','T=2π/√k；初始速度不改变线性无阻尼周期')
problem('Q7-3b','damping','阻力越大返回越快吗','曲线、根及指定时刻比较自查','默认4秒临界阻尼更近；慢根解释，不能推广所有初值')
problem('7-3-Q1','10-s3-after','不往返是否意味着不能越过','漏洞与反例自查','β3、v0−6约0.430409秒越过中心')
problem('7-3-Y1','damping','谁更靠近中心','HTML数据选择，改参清空判定','比较位移绝对值；默认B；差值≤1e−8米视为相同','交互/H1_阻尼与返回.html')
problem('7-3-Y2','forcing','短时增长能否保证同频','HTML先选择再揭晓；解释自查','B；有限窗口不能给同频的一般保证','交互/H2_同频与近频.html')
problem('7-3-C1','forcing','检验同频候选残差','Python选项核对，空白与非法分别记录','Ω2时B；指定其他十进制参数C')
problem('7-3-C2','damped-forcing','位移稳态峰与网格定位','Python选项核对，改参重算','β<√2为A，否则B；配方说明位置及网格距离界')
problem('Q7-3c','damped-forcing','调频对抗','HTML预测核对与游戏胜负分列；重开归零','0.2失败；0.7与1均胜；最小合格0.7','游戏/H3_调频对抗.html')
problem('7-3-J1','19-s6-after','用能量与初始状态辨认供能','解释自查，未并入自动完成','明确给定外力与速度反馈的依赖，指出零初值与扰动区别')
for i,cid in enumerate(['frontier','38-p2','41-p3'],1):problem(f'7-3-P{i}',cid,f'前沿卡P{i}三步探索','按卡内折叠参考解释与评价依据自查','参见该卡的三层提示；单个数值不替代整卡')
problem('Q7-3d','frontier','内部振子频移','比例计算及正文代码复用自查','s=1.44；单振子不决定整段带隙')
visible_titles={m[1]:m[2] for text in sources.values() for m in re.finditer(r'^### (?:🧠 思维实验|预测题) `([^`]+)`　(.+)$',text,re.M)}
for item in problems:
 if item['问题 ID'] in visible_titles:item['标题']=visible_titles[item['问题 ID']]
save('问题轨道/problems.json',problems)
print(json.dumps({'cells':len(entries),'body_experiments':6,'HTML':3,'resources':len(resources),'problems':len(problems)},ensure_ascii=False))
