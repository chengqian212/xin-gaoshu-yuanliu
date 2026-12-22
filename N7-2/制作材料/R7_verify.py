from pathlib import Path
import ast, contextlib, io, json, math, runpy
import matplotlib
matplotlib.use("Agg")
import numpy as np
from scipy.integrate import quad

ROOT=Path(__file__).resolve().parent.parent
with contextlib.redirect_stdout(io.StringIO()):
    ns=runpy.run_path(str(ROOT/"源稿/R7_准备.py"))
cases=[]
def note(name,ok,detail=None):
    if not ok: raise AssertionError((name,detail))
    cases.append({"id":name,"passed":True,"detail":detail})

def run(name,params):
    tree=ast.parse((ROOT/"源稿"/name).read_text(encoding="utf-8"))
    for item in tree.body:
        if isinstance(item,ast.Assign) and len(item.targets)==1 and isinstance(item.targets[0],ast.Name):
            key=item.targets[0].id
            if key in params:item.value=ast.Constant(params[key])
    ast.fix_missing_locations(tree)
    with contextlib.redirect_stdout(io.StringIO()) as output:
        exec(compile(tree,name,"exec"),ns)
    ns["plt"].close("all")
    return output.getvalue()

for H in [.5,1,2]:
    tracks=ns["race_tracks"](H);L=math.pi/2
    straight=math.hypot(L,H)*math.sqrt(2/(9.8*H))
    R=(L*L+H*H)/(2*L);end=2*math.atan(L/H)
    circle=math.sqrt(R/(2*9.8))*quad(lambda p:1/math.sqrt(math.sin(p)),0,end,epsabs=1e-11)[0]
    note(f"轨道{H}-端点",all(abs(t["x"][-1]-L)<1e-10 and abs(t["h"][-1]-H)<1e-10 for t in tracks))
    note(f"轨道{H}-独立直线时间",abs(tracks[0]["time"][-1]-straight)<1e-10)
    note(f"轨道{H}-独立圆弧积分",abs(tracks[1]["time"][-1]-circle)<1e-9)
    a,theta=ns["cycloid_fit"](L,H)
    # Independent numerical integration of ds/speed in theta, whose limit is finite.
    def cycloid_dt(q):
        return (2*a*math.sin(q/2))/math.sqrt(2*9.8*(2*a*math.sin(q/2)**2))
    ct=quad(cycloid_dt,0,theta,epsabs=1e-11)[0]
    note(f"轨道{H}-独立旋轮线积分",abs(tracks[2]["time"][-1]-ct)<1e-9)
    note(f"轨道{H}-时间递增",all(np.all(np.diff(t["time"])>0) for t in tracks))
    # Reconstruct the exact six-decimal table independently with scalar math.
    ds=round(math.hypot(L,H)/3,6)
    expect=sum(ds/round(math.sqrt(2*9.8*H*(i+.5)/3),6) for i in range(3))
    for label,answer,state in [("空白",None,"unanswered"),("错误",-1,"rejected"),
                                ("正确",round(expect,3),"passed"),("文字","a","invalid"),
                                ("布尔",True,"invalid"),("无穷",float("inf"),"invalid")]:
        ns["progress"].clear();run("R7_B1.py",{"H":H,"answer_C1":answer})
        note(f"C1-{H}-{label}",ns["progress"]["7-2-C1"]["state"]==state)
    for offset,state in [(.002,"passed"),(-.002,"passed"),(.00201,"rejected")]:
        ns["progress"].clear();run("R7_B1.py",{"H":H,"answer_C1":expect+offset})
        note(f"C1-{H}-容差{offset}",ns["progress"]["7-2-C1"]["state"]==state)

for c in [0,.25,.5]:
    # Integrate the independently derived reciprocal solution, not the code's distance formula.
    def vel(t):
        return 1/((.25+c)*math.exp(t)-c)
    s=quad(vel,0,1,epsabs=1e-12)[0]
    s0=4*(1-math.exp(-1))
    expect=round(s0,6)-round(s,6)
    note(f"C2-{c}-独立路程",abs(s-ns["glide_s"](1,c))<1e-10)
    for label,ans,state in [("空白",None,"unanswered"),("错误",10,"rejected"),
                            ("正确",round(expect,3),"passed"),("零差或负值",0,"passed" if c==0 else "rejected"),
                            ("非法",False,"invalid")]:
        ns["progress"].clear();run("R7_B3.py",{"c":c,"answer_C2":ans})
        note(f"C2-{c}-{label}",ns["progress"]["7-2-C2"]["state"]==state)
    for offset,state in [(.002,"passed"),(-.002,"passed"),(.00201,"rejected")]:
        ns["progress"].clear();run("R7_B3.py",{"c":c,"answer_C2":expect+offset})
        note(f"C2-{c}-容差{offset}",ns["progress"]["7-2-C2"]["state"]==state)

for k in [.5,1,2]:
    for v0 in [0,20]:
        run("R7_B2.py",{"k":k,"v0":v0})
        for t in [0,.3,2]:
            v=ns["linear_v"](t,k,v0)
            derivative=-k*(v0-9.8/k)*math.exp(-k*t)
            note(f"B2-{k}-{v0}-{t}",abs(derivative+k*v-9.8)<1e-10)
        note(f"B2-{k}-{v0}-初值",abs(ns["linear_v"](0,k,v0)-v0)<1e-12)

for qid,file,param,p0,p1,answerkey in [
    ("7-2-C1","R7_B1.py","H",1,.5,"answer_C1"),
    ("7-2-C2","R7_B3.py","c",.25,.5,"answer_C2")]:
    ns["progress"].clear();run(file,{param:p0,answerkey:None})
    target=ns["expected_C1"] if qid.endswith("C1") else ns["expected_C2"]
    run(file,{param:p0,answerkey:target});note(qid+"-先答对",ns["progress"][qid]["state"]=="passed")
    run(file,{param:p1,answerkey:target});note(qid+"-改参失效",ns["progress"][qid]["state"]=="stale")
    run(file,{param:p1,answerkey:None})
    new=ns["expected_C1"] if qid.endswith("C1") else ns["expected_C2"]
    run(file,{param:p1,answerkey:new});note(qid+"-重答",ns["progress"][qid]["state"]=="passed")

ns["progress"].clear();run("R7_B1.py",{"H":1,"answer_C1":None});run("R7_B3.py",{"c":.25,"answer_C2":None})
text=run("R7_完成.py",{});note("默认统计未作答","0/2已通过" in text and text.count("未作答")==2)
report={"version":"R7","result":"passed","cases":cases,"count":len(cases),
        "scope":"实际源代码参数/答案路径及独立数学期望；不代替浏览器与新内核验收"}
out=ROOT/"制作材料/证据/R7_计算与答题路径.json";out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(f"{len(cases)}项数学、变参与答题路径核对通过。")
