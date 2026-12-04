"""Extract UTF-8 cell blocks verbatim; builds only the explicitly supplied unit."""
import argparse
import json
import re
from pathlib import Path

def assemble(root):
    root = Path(root).resolve()
    markdown = (root/'源稿/正文.md').read_text(encoding='utf-8')
    code = (root/'源稿/实验.py').read_text(encoding='utf-8')
    mparts = re.split(r'<!-- cell: ([a-z0-9-]+) -->\n', markdown)
    cparts = re.split(r'^# %% ([a-z0-9-]+)\n', code, flags=re.M)
    md = {mparts[i]:mparts[i+1].strip()+'\n' for i in range(1,len(mparts),2)}
    py = {cparts[i]:cparts[i+1].strip()+'\n' for i in range(1,len(cparts),2)}
    order = ['opening','setup']
    for cid in md:
        if cid == 'opening': continue
        order.append(cid)
        if re.fullmatch(r'e\d\d-task',cid): order.append(cid[:3])
        if cid == 'completion-task': order.append('completion')
    cells = []
    for cid in order:
        kind = 'markdown' if cid in md else 'code'
        source = (md if kind == 'markdown' else py)[cid]
        if any(ord(c)<32 and c not in '\n\r\t' for c in source):
            raise ValueError('Unexpected control character')
        cell = dict(cell_type=kind,id=cid,metadata={},source=source)
        if cid == 'setup':
            cell['metadata'] = {'jupyter': {'source_hidden': True}, 'tags': ['hide-input']}
        if kind == 'code': cell.update(execution_count=None,outputs=[])
        cells.append(cell)
    metadata = {'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
                'language_info':{'name':'python','version':'3.11'},
                'unit_revision':'2026-12-04-r2', 'source_mode':'源稿/正文.md + 源稿/实验.py'}
    nb = dict(nbformat=4,nbformat_minor=5,metadata=metadata,cells=cells)
    return nb

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--unit',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--overwrite',action='store_true')
    args=parser.parse_args()
    root=Path(args.unit).resolve(); out=Path(args.output).resolve()
    if not out.is_relative_to(root) or out.suffix != '.ipynb': raise ValueError('Output must be a unit-local notebook')
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('w' if args.overwrite else 'x',encoding='utf-8') as stream:
        json.dump(assemble(root),stream,ensure_ascii=False,indent=1)
