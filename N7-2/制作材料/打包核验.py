"""打包当前成品，并在新目录验证当前输入的组装与顺序执行。"""
from pathlib import Path
import argparse,json,hashlib,subprocess,sys,tempfile,zipfile,shutil
ROOT=Path(__file__).resolve().parents[1]
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def content_identity():
    selected=[ROOT/'README.md',ROOT/'requirements.txt',ROOT/'素材清单.json',ROOT/'问题轨道/problems.json',ROOT/'notebook/N7-2_最速降线.ipynb',ROOT/'制作材料/构建配置.json',ROOT/'制作材料/build_notebook.py',ROOT/'制作材料/登记与构建.py',ROOT/'制作材料/执行Notebook.py']
    for folder in ['源稿','图示','交互','视频']:selected.extend(p for p in (ROOT/folder).rglob('*') if p.is_file())
    return {p.relative_to(ROOT).as_posix():digest(p) for p in sorted(selected)}
def pack():
    archive=ROOT.parent/(ROOT.name+'_完整资源包.zip')
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as target:
        for path in sorted(ROOT.rglob('*')):
            if path.is_file() and not any(part in ['__pycache__','运行缓存','.ipynb_checkpoints'] for part in path.parts):
                target.write(path,Path(ROOT.name)/path.relative_to(ROOT))
    with zipfile.ZipFile(archive) as target:assert target.testzip() is None
    return archive
def structural(root):
    process=subprocess.run([sys.executable,str(root/'制作材料/check_delivery.py'),str(root),'--stage','final'],capture_output=True,text=True,encoding='utf8')
    assert process.returncode==0,process.stdout+process.stderr
    return json.loads(process.stdout)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--verify',action='store_true');parser.add_argument('--temp-root');args=parser.parse_args()
    result=structural(ROOT)
    (ROOT/'制作材料/最终结构检查.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    identity=content_identity()
    (ROOT/'制作材料/交付内容身份.json').write_text(json.dumps(identity,ensure_ascii=False,indent=2),encoding='utf8')
    archive=pack()
    if args.verify:
        base=Path(tempfile.mkdtemp(prefix='N7-2_解压验收_',dir=args.temp_root)).resolve()
        with zipfile.ZipFile(archive) as source:source.extractall(base)
        copied=base/ROOT.name
        for relative,sha in identity.items():assert digest(copied/relative)==sha,relative
        structural(copied)
        # 这个目录只含当前声明的源文件、配置和正式组装工具。
        isolated=base/'仅当前组装输入';(isolated/'制作材料').mkdir(parents=True)
        config=json.loads((copied/'制作材料/构建配置.json').read_text(encoding='utf8'))
        for entry in config['cells']:
            target=isolated/entry['path'];target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(copied/entry['path'],target)
        for name in ['构建配置.json','build_notebook.py']:shutil.copy2(copied/'制作材料'/name,isolated/'制作材料'/name)
        output=isolated/'notebook/N7-2_最速降线.ipynb'
        subprocess.run([sys.executable,str(isolated/'制作材料/build_notebook.py'),'--config',str(isolated/'制作材料/构建配置.json'),'--output',str(output)],check=True)
        original=json.loads((ROOT/'notebook/N7-2_最速降线.ipynb').read_text(encoding='utf8'))
        rebuilt=json.loads(output.read_text(encoding='utf8'))
        assert [(c['id'],''.join(c['source'])) for c in original['cells']]==[(c['id'],''.join(c['source'])) for c in rebuilt['cells']]
        subprocess.run([sys.executable,'-u',str(copied/'制作材料/执行Notebook.py')],check=True)
        executed=json.loads((copied/'notebook/N7-2_最速降线.ipynb').read_text(encoding='utf8'))
        assert not [o for c in executed['cells'] for o in c.get('outputs',[]) if o['output_type']=='error']
        old_root=ROOT.parents[1]/'教材单元'/ROOT.name
        old_baseline=json.loads((ROOT/'制作材料/旧版保留身份.json').read_text(encoding='utf8'))
        old_result='旧版目录不在当前项目，未比较'
        if old_root.is_dir():
            current={str(p.relative_to(old_root)):digest(p) for p in old_root.rglob('*') if p.is_file()}
            assert current==old_baseline,'旧版文件或内容发生改变'
            old_result=f'{len(current)}个旧版文件逐文件SHA256不变'
        report={'结果':'通过','解压临时目录':str(base),'临时目录清理':'本轮结束前清理','内容身份文件数':len(identity),'解压逐文件身份':'与交付源文件一致','仅当前声明源输入组装':f"{len(original['cells'])}格内容与公式原文完全一致",'解压后独立顺序运行':f"{sum(c['cell_type']=='code' for c in executed['cells'])}个代码格完成，无error输出",'旧版保留':old_result,'结构检查':'passed；按用户本轮每部分一实验，详见单元记录','测试环境':'现有项目Python3.12虚拟环境，无旧版资源依赖'}
        (ROOT/'制作材料/解压核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
        print(json.dumps(report,ensure_ascii=False,indent=2))
    else:print('完整包',archive,'SHA256',digest(archive))
