"""按当前声明输入原样组装；保留已有素材清单、题目登记和版本标记。"""
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(ROOT/'制作材料/build_notebook.py'),'--config',str(ROOT/'制作材料/构建配置.json'),'--output',str(ROOT/'notebook/N7-2_最速降线.ipynb'),'--overwrite'],check=True)
print('已按当前源稿组装。请重新顺序运行以生成输出，素材清单与题目登记保持不变。')
