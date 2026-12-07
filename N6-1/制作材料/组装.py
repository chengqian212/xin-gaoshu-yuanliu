"""从UTF-8源稿原样组装Notebook；不执行计算。"""
import json
import re
from pathlib import Path
import nbformat

ROOT = Path(__file__).resolve().parents[1]
source_files = ['正文主线.md', '前沿.md']
text = '\n'.join((ROOT/'源稿'/p).read_text(encoding='utf-8') for p in source_files)
parts = re.split(r'<!-- (cell|code):([^>]+) -->\s*\n', text)
cells, order = [], []
for i in range(1, len(parts), 3):
    kind, name, body = parts[i:i+3]
    if kind == 'code':
        path = ROOT/'源稿'/name.strip()
        source = path.read_text(encoding='utf-8').rstrip()+'\n'
        cid = path.stem
        cell = nbformat.v4.new_code_cell(source, id=cid)
        order.append({'id': cid, 'type': 'code', 'source': '源稿/'+path.name})
    else:
        source = body.strip()+'\n'
        cid = name.strip()
        cell = nbformat.v4.new_markdown_cell(source, id=cid)
        origin = next(p for p in source_files if f'<!-- cell:{cid} -->' in (ROOT/'源稿'/p).read_text(encoding='utf-8'))
        order.append({'id': cid, 'type': 'markdown', 'source': '源稿/'+origin, 'marker': cid})
    if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', source):
        raise ValueError(f'{cid}含非法控制字符')
    cells.append(cell)
    if cid == 'prepare':
        cell.metadata['jupyter'] = {'source_hidden': True}
nb = nbformat.v4.new_notebook(cells=cells, metadata={
    'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
    'language_info': {'name': 'python', 'version': '3.12'},
    'revision': '2026-12-07', 'source_mode': 'utf8-files'})
nbformat.validate(nb)
publication_file = ROOT/'制作材料/GitHub发布配置.json'
publication = json.loads(publication_file.read_text(encoding='utf-8')) if publication_file.exists() else {}
destination = ROOT/'notebook'/publication.get('notebook_filename', f'{ROOT.name}.ipynb')
nbformat.write(nb, destination)
(ROOT/'制作材料/构建配置.json').write_text(json.dumps({
    'mode': 'source-files', 'notebook': str(destination.relative_to(ROOT)),
    'builder': '制作材料/组装.py', 'cells': order}, ensure_ascii=False, indent=2), encoding='utf-8')
print('组装完成', len(cells), '格')
