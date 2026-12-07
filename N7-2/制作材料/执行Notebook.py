from pathlib import Path
import os, sys, json, time
ROOT=Path(__file__).resolve().parents[1]
for variable, folder in [('JUPYTER_RUNTIME_DIR','jupyter'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','matplotlib')]:
    path=ROOT/'制作材料/运行缓存'/folder
    path.mkdir(parents=True,exist_ok=True)
    os.environ[variable]=str(path)
import nbformat
from nbclient import NotebookClient
path=ROOT/'notebook/N7-2_最速降线.ipynb'
nb=nbformat.read(path,as_version=4)
def progress(cell,cell_index,execute_reply,**kwargs):
    print('完成',cell_index,cell.get('id'),flush=True)
print('启动内核',sys.executable,flush=True)
client=NotebookClient(nb,timeout=120,startup_timeout=40,kernel_name='python3',resources={'metadata':{'path':str(path.parent)}},on_cell_executed=progress)
client.execute()
nbformat.write(nb,path)
print('全部代码格执行成功',flush=True)
