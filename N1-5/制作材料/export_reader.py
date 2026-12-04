"""Export the executed Notebook with GitHub-hosted illustration links."""
from pathlib import Path
import base64
import hashlib
import json
import re
from urllib.parse import quote
import nbformat
from nbconvert import HTMLExporter


def export_reader(root):
    root = Path(root).resolve()
    manifest_path = root / '素材清单.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    raw_base = manifest['publication']['raw_base']
    notebook_path = root / manifest['notebook']
    notebook = nbformat.read(notebook_path, as_version=4)
    preview = notebook_path.with_name(notebook_path.stem + '_阅读预览.html')
    head = preview.read_text(encoding='utf-8').split('<body', 1)[0]
    images = {}
    resources = [r for r in manifest['resources'] if r.get('role') != 'calculation_output']
    for cell in notebook.cells:
        for index, output in enumerate(cell.get('outputs', [])):
            data = output.get('data', {}).get('image/png')
            if not data:
                continue
            if isinstance(data, list):
                data = ''.join(data)
            blob = base64.b64decode(data)
            relative = f'图示/计算输出/{cell.id}-{index + 1}.png'
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(blob)
            url = raw_base + quote(relative, safe='/')
            images[hashlib.sha256(blob).hexdigest()] = url
            resources.append({'id': f'output-{cell.id}-{index + 1}', 'type': 'image',
                              'role': 'calculation_output', 'path': '../' + relative,
                              'url': url, 'cell_id': cell.id, 'storage': 'github'})
    html, _ = HTMLExporter().from_notebook_node(notebook)
    html = head + '<body' + html.split('<body', 1)[1]

    def replace_output(match):
        digest = hashlib.sha256(base64.b64decode(match.group(1))).hexdigest()
        if digest not in images:
            raise ValueError('预览中的计算图没有对应的Notebook输出')
        return 'src="' + images[digest] + '"'

    html = re.sub(r'src="data:image/png;base64,([^\"]+)"', replace_output, html)
    preview.write_text(html, encoding='utf-8')
    manifest['resources'] = resources
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return {'preview': str(preview), 'hosted_output_images': len(images)}


if __name__ == '__main__':
    print(json.dumps(export_reader(Path(__file__).resolve().parents[1]), ensure_ascii=False))
