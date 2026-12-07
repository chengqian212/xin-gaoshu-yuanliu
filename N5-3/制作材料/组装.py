"""从单元内 UTF-8 源文件组装，不执行课堂代码。"""
import json
from pathlib import Path
import ast

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT/'制作材料/构建配置.json'

def build():
    config = json.loads(CONFIG.read_text(encoding='utf-8'))
    cells = []
    for item in config['cells']:
        path = (ROOT/item['path']).resolve()
        if not path.is_relative_to(ROOT):
            raise ValueError('源文件越出单元')
        source = path.read_text(encoding='utf-8')
        if any(ord(c)<32 and c not in '\n\r\t' for c in source):
            raise ValueError(f'异常控制字符 {path}')
        cell = dict(id=item['id'],cell_type=item['cell_type'],metadata={},source=source)
        if item['cell_type']=='code':
            ast.parse(source)
            cell.update(execution_count=None,outputs=[])
        cells.append(cell)
    nb = dict(nbformat=4,nbformat_minor=5,metadata=config['metadata'],cells=cells)
    output = ROOT/config['notebook']
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    print(f'组装 {len(cells)} 格，源文件原样保存')

if __name__=='__main__':
    build()
