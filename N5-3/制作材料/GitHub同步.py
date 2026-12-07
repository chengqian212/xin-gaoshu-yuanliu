from pathlib import Path
from urllib.parse import quote
import json, re, hashlib, shutil, zipfile, sys
import nbformat
from nbconvert import HTMLExporter

TASK=Path(__file__).resolve().parent
R=Path(r'D:\Qian_Cheng\Documents\DP\高数源流_动态教材\新-教材单元\N5-3_无穷远的面积')
REPO=TASK/'轻量仓库'
RAW='https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N5-3/'
PAGE='https://chengqian212.github.io/xin-gaoshu-yuanliu/N5-3/'
GH='https://github.com/chengqian212/xin-gaoshu-yuanliu/blob/main/N5-3/'
def url(base,path):return base+quote(str(path).replace('\\','/'),safe='/')
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    np=R/'notebook/N5-3_无穷远的面积.ipynb'
    before=nbformat.read(np,4)
    base=TASK/'发布前计算身份.json'
    code=lambda nb:{c.id:dict(source=c.source,outputs=c.outputs,execution_count=c.execution_count) for c in nb.cells if c.cell_type=='code'}
    if not base.exists():save(base,code(before))
    manifest=json.loads((R/'素材清单.json').read_text(encoding='utf-8'))
    replacements={}
    for res in manifest['resources']:
        local=res.get('local_path',res['path'])
        relative=local.removeprefix('../')
        remote=url(PAGE if res['type'] in ['interactive','video'] else RAW,relative)
        replacements[local]=remote
        replacements[res['path']]=remote
        res.update(local_path=local,path=remote,storage='remote',url=remote,
                   publication_evidence='制作材料/GitHub同步核验.json')
    for p in (R/'源稿').glob('*.md'):
        text=p.read_text(encoding='utf-8')
        for old,new in replacements.items():text=text.replace('('+old+')','('+new+')')
        p.write_text(text,encoding='utf-8')
    config=json.loads((R/'制作材料/构建配置.json').read_text(encoding='utf-8'))
    cells={c.id:c for c in before.cells}
    for item in config['cells']:
        source=(R/item['path']).read_text(encoding='utf-8')
        if cells[item['id']].cell_type=='markdown':cells[item['id']].source=source
        else:assert cells[item['id']].source==source
    assert code(before)==json.loads(base.read_text(encoding='utf-8'))
    before.metadata.revision='2026-12-07-r4-github'
    config['metadata']['revision']=before.metadata.revision
    save(R/'制作材料/构建配置.json',config)
    nbformat.validate(before);nbformat.write(before,np)
    html,_=HTMLExporter(template_name='lab').from_notebook_node(before)
    (np.parent/'阅读预览.html').write_text(html,encoding='utf-8')
    save(R/'素材清单.json',manifest)
    pp=R/'问题轨道/problems.json';problems=json.loads(pp.read_text(encoding='utf-8'))
    for p in problems:
        pos=p['相关教材位置']
        if not pos.startswith('https://'):p['相关教材位置']=url(GH,pos.split('#')[0])+'#'+pos.split('#')[-1]
        p['资源']='配图、视频及交互页使用Notebook题旁的GitHub原文件或GitHub Pages链接'
    save(pp,problems)
    usage=R/'使用说明.md';t=usage.read_text(encoding='utf-8')
    t=t.replace('完整包移动时请保留目录关系。','图片、视频和交互入口均使用GitHub绝对链接，查看素材需要联网。完整包仍保留素材文件。')
    t=t.replace('前沿卡文献需要联网，计算本身可离线完成。','前沿卡文献需要联网，安装依赖后的计算实验本身可离线完成。')
    if '在线阅读' not in t:t+='\n[在线阅读]('+url(PAGE,'notebook/阅读预览.html')+') · [GitHub Notebook]('+url(GH,'notebook/N5-3_无穷远的面积.ipynb')+')\n'
    usage.write_text(t,encoding='utf-8')
    record=R/'制作材料/单元记录.md';t=record.read_text(encoding='utf-8')
    if '## GitHub同步 r4' not in t:
        t=t.replace('# N5-3 单元记录\n','# N5-3 单元记录\n\n## GitHub同步 r4\n\n用户明确要求发布到chengqian212/xin-gaoshu-yuanliu的main分支N5-3路径，并将本地素材插入同步为GitHub链接。图片与视频使用原文件链接，交互使用GitHub Pages。正文、源稿、素材清单与问题登记同步；代码、输出、执行计数保持不变。r3以下为此前内容与格式验收历史。发布核验见GitHub同步核验.json；运行与数学证据因计算及公式未变而复用。\n',1)
    record.write_text(t,encoding='utf-8')
    # Preserve old delivery tools as historical evidence; this publication script owns the remote-link package.
    report=R/'制作材料/GitHub同步核验.json'
    if not report.exists():save(report,{'revision':'2026-12-07-r4-github','repository':GH.split('/blob/')[0],'code_outputs_counts_unchanged':True,'resources':16,'remote_checks':'pending','frontend':'pending'})
    assert not any(re.search(r'\]\(\.\./(?:图示|交互|视频)/',c.source) for c in before.cells if c.cell_type=='markdown')
    # Select only finished unit files, canonical sources and reproducible build configuration.
    selected=[np,np.parent/'阅读预览.html',usage,R/'requirements.txt',R/'素材清单.json',pp]
    selected += [p for d in ['图示','视频','交互','源稿'] for p in (R/d).iterdir() if p.is_file()]
    selected += [R/'制作材料'/s for s in ['组装.py','构建配置.json','单元记录.md','来源与修订核对.md','GitHub同步核验.json']]
    own=R/'制作材料/GitHub同步.py';shutil.copyfile(__file__,own);selected.append(own)
    inventory={str(p.relative_to(R)):sha(p) for p in selected}
    save(TASK/'发布文件身份.json',inventory)
    for p in selected:
        dst=REPO/'N5-3'/p.relative_to(R);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
    # Full local package also retains prior production and verification evidence.
    full=list(selected)
    for name in ['本轮核验报告.json','本轮前端核验.json','本轮结构检查.json','文字格式核验.json','文字格式修订记录.md','文字格式基线.json','文字格式核验.py','本轮主线对照.md','旧稿基线.json']:
        full.append(R/'制作材料'/name)
    package=R.parent/(R.name+'_完整资源包.zip')
    with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED) as z:
        names=set()
        for p in sorted(set(full)):
            name=(Path(R.name)/p.relative_to(R)).as_posix();z.write(p,name);names.add(name)
        with zipfile.ZipFile(TASK/'同步前/完整资源包.zip') as old:
            for name in old.namelist():
                if name not in names:z.writestr(name,old.read(name))
    with zipfile.ZipFile(package) as z:assert z.testzip() is None
    package.with_suffix('.zip.sha256').write_text(sha(package)+'  '+package.name+'\n',encoding='utf-8')
    shutil.copyfile(package,REPO/package.name)
    shutil.copyfile(package.with_suffix('.zip.sha256'),REPO/(package.name+'.sha256'))
    readme=REPO/'README.md'
    if readme.exists():
        text=readme.read_text(encoding='utf-8')
        if '## N5-3 · 无穷远的面积' not in text:
            text+='\n\n## N5-3 · 无穷远的面积\n\n'
            text+='- [在线阅读]('+url(PAGE,'notebook/阅读预览.html')+')\n'
            text+='- [打开 Notebook]('+url(GH,'notebook/N5-3_无穷远的面积.ipynb')+')\n'
            text+='- [素材与使用说明]('+url(GH,'使用说明.md')+')\n'
            text+='- [完整资源包]('+url(RAW.removesuffix('N5-3/'),package.name)+')\n'
            readme.write_text(text,encoding='utf-8')
    print(json.dumps({'unit_files':len(selected),'resources':len(manifest['resources']),'code_outputs_counts':'identical','local_package_sha256':sha(package)},ensure_ascii=True))
if __name__=='__main__':main()
