from pathlib import Path
from build_notebook import build
r=Path(__file__).resolve().parents[1]
print(build(r/'制作材料/构建配置.json',r/'notebook'/f'{r.name}.ipynb',overwrite=True))
