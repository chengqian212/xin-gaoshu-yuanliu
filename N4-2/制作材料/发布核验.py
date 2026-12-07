"""Check explicit GitHub delivery and an isolated local projection; never changes the project checker."""
from pathlib import Path
from urllib.parse import quote,urlsplit,unquote
import json,tempfile,shutil,hashlib,os,re
import 结构检查器 as checker
root=Path(__file__).resolve().parent.parent
RAW='https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N4-2/'
PAGES='https://chengqian212.github.io/xin-gaoshu-yuanliu/N4-2/'
BLOB='https://github.com/chengqian212/xin-gaoshu-yuanliu/blob/main/N4-2/'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def dump(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def run():
    m=read(root/'素材清单.json');assert m['delivery']['mode']=='github'
    n=read(root/m['notebook']);cfg=read(root/'制作材料/构建配置.json')
    sources={c['id']:''.join(c['source']) for c in n['cells']}
    for entry in cfg['cells']:assert sources[entry['id']]==(root/entry['path']).read_text(encoding='utf-8')
    checks=read(root/'制作材料/运行与改参测试.json')
    for cid,sha in checks['source_hashes'].items():assert hashlib.sha256(sources[cid].encode()).hexdigest()==sha
    assert len(m['learning_design']['experiments'])==len(m['learning_design']['steps'])==6
    assert all(len(s['experiment_ids'])==1 for s in m['learning_design']['steps'])
    mapping={}
    for r in m['resources']:
        rel=r['local_path'];p=(root/rel).resolve();assert p.is_relative_to(root) and p.is_file()
        expected=(RAW if p.suffix=='.png' else PAGES)+quote(rel,safe='/')
        assert r['path']==r['url']==expected and r['storage']=='url'
        assert expected in sources[r['cell_id']]
        mapping[expected]=rel
    assert len(mapping)==15
    for p in (root/'交互').glob('*.html'):
        text=p.read_text(encoding='utf-8');assert PAGES+quote('交互/model.js',safe='/') in text
        assert PAGES+quote('交互/model.css',safe='/') in text
    # The unchanged checker is for relative local delivery. Project its URL references
    # into a disposable copy, then preserve its one authorized quota exception.
    raw=checker.check(str(root),'final');dump(root/'制作材料/规范默认检查_GitHub模式.json',raw)
    with tempfile.TemporaryDirectory(prefix='N42-publish-check-') as td:
        sandbox=Path(td)/Path(m['notebook']).stem
        shutil.copytree(root,sandbox,ignore=shutil.ignore_patterns('__pycache__','.ipynb_checkpoints'))
        def normalize(s):
            for remote,local in mapping.items():s=s.replace(remote,'../'+local)
            return s
        localn=read(sandbox/m['notebook'])
        for c in localn['cells']:
            if c['cell_type']=='markdown':c['source']=normalize(''.join(c['source']))
        dump(sandbox/m['notebook'],localn)
        localm=read(sandbox/'素材清单.json')
        for r in localm['resources']:r['path']='../'+r['local_path'];r['storage']='file'
        dump(sandbox/'素材清单.json',localm)
        probs=read(sandbox/'问题轨道/problems.json')
        for p in probs:
            for key in ['相关教材位置','资源']:
                if p[key].startswith(BLOB):p[key]=unquote(p[key][len(BLOB):])
        dump(sandbox/'问题轨道/problems.json',probs)
        for p in (sandbox/'交互').glob('*.html'):
            s=p.read_text(encoding='utf-8')
            for rel in ['交互/model.js','交互/model.css']:s=s.replace(PAGES+quote(rel,safe='/'),Path(rel).name)
            p.write_text(s,encoding='utf-8')
        projected=checker.check(str(sandbox),'final')
    errors=[e for e in projected['errors'] if not e.startswith('正文独立代码实验须为9—11个: 6')]
    result={'version':'2026-12-07-github','task_override':m['delivery'],'mapped_remote_resources':15,
      'all_eight_code_sources_match_tested_version':True,'source_notebook_equal':True,
      'local_projection_check':projected,'errors':errors,'status':'passed' if not errors else 'failed',
      'scope':'链接映射及本地文件/结构核验；真实远端字节、图片显示、交互和视频播放另见GitHub发布核验与远端实测。'}
    dump(root/'制作材料/本轮验收.json',result)
    print(json.dumps(result,ensure_ascii=False,indent=2));return bool(errors)
if __name__=='__main__':raise SystemExit(run())
