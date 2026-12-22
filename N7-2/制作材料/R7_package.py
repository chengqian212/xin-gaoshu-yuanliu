from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys,tempfile,zipfile
import nbformat

ROOT=Path(__file__).resolve().parent.parent
PROJECT=ROOT.parent.parent
ZIP=ROOT.parent/(ROOT.name+"_完整资源包.zip")
EVIDENCE=ROOT/"制作材料/证据"

def files():
    selected={ROOT/p for p in ["README.md","使用说明.md","requirements.txt","素材清单.json",
        "问题轨道/problems.json","notebook/N7-2_最速降线.ipynb","Manim源码/V7_2_科普.py",
        "Manim源码/README.md","交互/H7-2a_轨道数据.js","制作材料/构建配置.json",
        "制作材料/环境说明.md","制作材料/单元记录.md","制作材料/单元方案.html",
        "制作材料/方案素材清单.json","制作材料/GitHub发布配置.json","制作材料/提示素材.json","阅读预览.html"]}
    selected.update((ROOT/"源稿").glob("R7_*"))
    selected.update((ROOT/"制作材料").glob("R7_*.py"))
    selected.add(ROOT/"制作材料/R7_html_verify.cjs")
    record=(ROOT/"制作材料/单元记录.md").read_text(encoding="utf-8")
    identity=re.search(r"当前文件身份：\[s-[0-9a-f]+\]\((快照/[^)]+)\)",record)
    if identity:selected.add(ROOT/"制作材料"/identity[1])
    # Post-commit receipts cannot be embedded into the commit they identify.
    # Keep them local so a later download never replaces the new receipt with an old one.
    post_commit = {"R7_GitHub教材提交.json", "R7_GitHub同步回本地.json"}
    selected.update(p for p in EVIDENCE.glob("R7_*.json")
                    if "临时" not in p.name and p.name not in post_commit)
    selected.update(EVIDENCE.glob("R7_视频*秒.png"))
    selected.update(EVIDENCE.glob("R7_显示_*.jpg"))
    selected.update(EVIDENCE.glob("R7_原生预览_*.jpg"))
    selected.update(EVIDENCE.glob("R7_提示_*.png"))
    selected.add(EVIDENCE/"R7_视频公式复核.png")
    m=json.loads((ROOT/"素材清单.json").read_text(encoding="utf-8"))
    selected.update((ROOT/"notebook"/r.get("local_path",r["path"])).resolve()
                    for r in m["resources"])
    for p in selected:
        if not p.is_file() or not p.resolve().is_relative_to(ROOT):
            raise ValueError(str(p))
    return sorted(selected)

def make_zip():
    selected=files()
    with zipfile.ZipFile(ZIP,"w",zipfile.ZIP_DEFLATED) as z:
        for p in selected:z.write(p,ROOT.name+"/"+p.relative_to(ROOT).as_posix())
    return selected

def main():
    # Preserve the previous bundle before replacing the authorized current package.
    old=PROJECT/"制作记录/N7-2_R7重制前/原完整资源包.zip"
    if ZIP.exists() and not old.exists():shutil.copy2(ZIP,old)
    selected=make_zip()
    verify_parent=PROJECT/"交付包/复查";verify_parent.mkdir(exist_ok=True,parents=True)
    work=Path(tempfile.mkdtemp(prefix="N72_R7_",dir=verify_parent))
    with zipfile.ZipFile(ZIP) as z:
        assert z.testzip() is None
        z.extractall(work)
    extracted=work/ROOT.name
    for p in selected:
        q=extracted/p.relative_to(ROOT)
        assert p.read_bytes()==q.read_bytes(),str(p)
    # Rebuild using only current declared sources and current assembler.
    isolated=work/"isolated"
    (isolated/"制作材料").mkdir(parents=True)
    (isolated/"源稿").mkdir()
    for p in (ROOT/"源稿").glob("R7_*"):shutil.copy2(p,isolated/"源稿"/p.name)
    for p in ["R7_build.py","R7_hints.py","构建配置.json","提示素材.json"]:
        shutil.copy2(ROOT/"制作材料"/p,isolated/"制作材料"/p)
    (isolated/"图示").mkdir()
    for p in (ROOT/"图示").glob("F7-2_hint_*.svg"):shutil.copy2(p,isolated/"图示"/p.name)
    subprocess.run([sys.executable,str(isolated/"制作材料/R7_build.py")],check=True,capture_output=True)
    original=nbformat.read(ROOT/"notebook/N7-2_最速降线.ipynb",as_version=4)
    rebuilt=nbformat.read(isolated/"notebook/N7-2_最速降线.ipynb",as_version=4)
    assert [(c.id,c.cell_type,c.source) for c in original.cells]==[(c.id,c.cell_type,c.source) for c in rebuilt.cells]
    # Execute the newly extracted copy, not the previously tested local notebook.
    r=subprocess.run([sys.executable,str(extracted/"制作材料/R7_execute.py")],
                     capture_output=True,text=True,encoding="utf-8",timeout=180)
    if r.returncode:
        raise RuntimeError(r.stdout+r.stderr)
    report={"version":original.metadata.get("gaoshu",{}).get("version","R7"),"result":"文件、隔离重建与新解压内核运行通过；真实前端仍待验",
        "file_count":len(selected),"unzip_byte_identity":True,"isolated_rebuild_source_identity":True,
        "cells":len(original.cells),"code_cells":5,"fresh_extracted_kernel":"passed",
        "frontend":"pending","extracted_path":str(extracted.relative_to(PROJECT)),
        "excluded":"R4旧资源与旧源稿、缓存、Manim临时分片、早期HTML导出、环境目录不进入当前包"}
    (EVIDENCE/"R7_完整包核验.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    return report

if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False))
