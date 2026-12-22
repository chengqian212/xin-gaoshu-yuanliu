"""Read UTF-8 Markdown sections and separate Python files without rewriting formulas."""
import json
from pathlib import Path
import re
import nbformat

ROOT = Path(__file__).resolve().parent.parent
def build(output=None):
    config=json.loads((ROOT/"制作材料/构建配置.json").read_text(encoding="utf-8"))
    text = (ROOT/config["markdown_source"]).read_text(encoding="utf-8")
    parts = re.split(r"<!-- cell:([\w-]+) -->\s*", text)
    sections = {parts[i]: parts[i+1].strip()+"\n" for i in range(1,len(parts),2)}
    if config.get("hint_adapter"):
        from R7_hints import adapt
        manifest=json.loads((ROOT/config["hint_adapter"]["manifest"]).read_text(encoding="utf-8"))
        sections={key:adapt(value,manifest) for key,value in sections.items()}
    cells=[]
    for entry in config["cells"]:
        item=entry["id"]
        if entry["cell_type"]=="code":
            path=(ROOT/entry["path"]).resolve()
            if not path.is_relative_to(ROOT):raise ValueError("Source must stay in unit")
            source=path.read_text(encoding="utf-8")
            cell=nbformat.v4.new_code_cell(source)
        else:
            cell=nbformat.v4.new_markdown_cell(sections[entry["section"]])
        cell.id=item
        if any(ord(c)<32 and c not in "\n\r\t" for c in cell.source):
            raise ValueError("Unexpected control character")
        cells.append(cell)
    nb=nbformat.v4.new_notebook(cells=cells)
    nb.metadata.update(kernelspec={"display_name":"Python 3","language":"python","name":"python3"},
                       language_info={"name":"python","version":"3.12"},
                       gaoshu={"unit":"N7-2","version":config.get("version","R7"),"source_mode":"UTF-8 sources",
                               "hint_adapter":config.get("hint_adapter",{}).get("mode","details")})
    target=Path(output) if output else ROOT/"notebook/N7-2_最速降线.ipynb"
    target.parent.mkdir(exist_ok=True,parents=True);nbformat.write(nb,target)
    return target

if __name__=="__main__":
    print(build())
