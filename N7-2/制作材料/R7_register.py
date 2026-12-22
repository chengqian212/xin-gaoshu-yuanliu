from pathlib import Path
import json, re, nbformat
ROOT=Path(__file__).resolve().parent.parent
nb=nbformat.read(ROOT/"notebook/N7-2_最速降线.ipynb",as_version=4)
plan=json.loads((ROOT/"制作材料/方案素材清单.json").read_text(encoding="utf-8"))
resources=[]
for a in plan["assets"]:
    item={k:v for k,v in a.items() if k in ("id","type","role","storage","path","source_path","scene_name","render_command")}
    if item["type"]=="html": item["type"]="interactive"
    if not item["path"].startswith("https://"):
        item["path"]="../"+item["path"]
    else:
        item["url"]=item["path"]
        item["local_path"]="../"+a["local_path"].removeprefix("../")
    if "source_path" in item:
        if not item["source_path"].startswith("https://"):
            item["source_path"]="../"+item["source_path"]
        elif "local_source_path" in a:
            item["local_source_path"]="../"+a["local_source_path"].removeprefix("../")
    item["cell_id"]=next(c.id for c in nb.cells if item["path"] in c.source)
    item.update(required=True,status="produced",
                checks={"functional":item["type"]=="image","frontend":False},
                evidence="制作材料/证据；图片核图、数学验证与Manim渲染已做，浏览器前端待验")
    resources.append(item)
components=dict(opening=["r7-opening"],story=["r7-act1","r7-time-explain","r7-act4"],
 thought_experiment=["r7-act1","r7-e2"],prediction=["r7-act1","r7-e2","r7-act4"],
 core_calculation=["r7-act2","r7-act4"],modern_comparison=["r7-linear","r7-time-explain","r7-act4"],
 explanation=["r7-time-explain","r7-linear-explain","r7-review"],
 completion=["r7-references","r7-completion"],frontier_cards=["r7-frontier"])
experiments=[{"id":f"B{i}","task_cells":[cid],"code_cells":[f"r7-b{i}"]}
 for i,cid in enumerate(["r7-act2","r7-linear","r7-act4"],1)]
steps=[]
for c in nb.cells:
    if c.cell_type!="markdown" or c.id in ("r7-frontier","r7-references"):continue
    eid={"r7-act2":["B1"],"r7-time-explain":["B1"],"r7-linear":["B2"],
         "r7-e2":["B2"],"r7-linear-explain":["B2"],"r7-act4":["B3"],"r7-review":["B3"]}.get(c.id,[])
    steps.append({"id":c.id,"cell_ids":[c.id],"experiment_ids":eid})
manifest={"notebook":"notebook/N7-2_最速降线.ipynb","version":nb.metadata.get("gaoshu",{}).get("version","R7"),
          "requirements":plan["requirements"],"resources":resources,
          "components":components,"learning_design":{"experiments":experiments,"steps":steps}}
(ROOT/"素材清单.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
questions=[]
for qid,title,cid,answer in [
 ("7-2-E1","同端点轨道的快慢","r7-act1","先预测，默认C最快；纸上理由与三层解释自查"),
 ("7-2-C1","三个小段的时间和","r7-act2","按6位小数表逐段相除后相加，误差0.002秒；默认None，变H重答"),
 ("7-2-E2","速度差的减半时间","r7-e2","差值满足d′+kd=0，d=20exp(−kt)；减半时间ln2/k，k从1改2时减半；初值C为−9.8或10.2，人工自查"),
 ("7-2-C2","平方阻力对路程的影响","r7-act4","前1秒c=0路程减当前c路程，误差0.002米；c=0时差零"),
 ("7-2-P1","变分法 → 最优控制","r7-frontier","有限转向与放宽航门两步；各有三层评价依据，人工自查")]:
    questions.append({"问题 ID":qid,"轨道与级别":"①复现" if qid!="7-2-P1" else "③开放",
      "标题":title,"相关教材位置":f"notebook/N7-2_最速降线.ipynb#{cid}",
      "前置建议":"按正文顺序阅读、先运行准备格；普通计算无需从零编程",
      "判分方式":answer,"参考解法":f"对应题面三层折叠解释；{answer}",
      "资源":"素材清单.json及正文就近资源","来源与更新时间":"R7本轮；数学见同济7.4，历史与前沿见正文原文链接及制作材料/单元记录.md来源表",
      "状态":"在架","过程文档要求":""})
(ROOT/"问题轨道/problems.json").write_text(json.dumps(questions,ensure_ascii=False,indent=2),encoding="utf-8")
print("正式清单：",len(resources),"资源；",len(questions),"问题。前端状态保持待验。")

if __name__=="__main__":pass
