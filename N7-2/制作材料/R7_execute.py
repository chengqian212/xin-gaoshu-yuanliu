from pathlib import Path
import json,sys,asyncio
import nbformat
from nbclient import NotebookClient

if sys.platform=="win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
ROOT=Path(__file__).resolve().parent.parent
def execute(root=ROOT):
    p=root/"notebook/N7-2_最速降线.ipynb"
    nb=nbformat.read(p,as_version=4)
    NotebookClient(nb,timeout=120,kernel_name="python3",
                   resources={"metadata":{"path":str(p.parent)}}).execute()
    errors=[o for c in nb.cells if c.cell_type=="code" for o in c.outputs if o.output_type=="error"]
    if errors:raise RuntimeError(errors)
    nbformat.write(nb,p)
    report={"version":nb.metadata.get("gaoshu",{}).get("version","R7"),"kernel":"python3 / Python 3.12",
            "code_cells":[{"id":c.id,"execution_count":c.execution_count,
                           "output_types":[o.output_type for o in c.outputs]}
                          for c in nb.cells if c.cell_type=="code"],
            "error_outputs":0,"scope":"新内核默认顺序执行；不等于目标阅读器UI实测"}
    out=root/"制作材料/证据/R7_新内核运行.json";out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    return report
if __name__=="__main__":
    print(json.dumps(execute(),ensure_ascii=False))
