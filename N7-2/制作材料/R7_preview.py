"""Export the current Notebook with Jupyter nbconvert, without rewriting its content."""
from pathlib import Path
import nbformat
from nbconvert import HTMLExporter

ROOT = Path(__file__).resolve().parent.parent

def build():
    notebook = nbformat.read(ROOT / "notebook/N7-2_最速降线.ipynb", as_version=4)
    exporter = HTMLExporter(template_name="lab")
    exporter.exclude_input_prompt = True
    exporter.exclude_output_prompt = True
    html, _ = exporter.from_notebook_node(notebook, resources={"metadata": {"name": "最速降线"}})
    style = """
<style id="n72-reading-style">
body {font-family:system-ui,"Microsoft YaHei","Noto Sans CJK SC",sans-serif;color:#233142}
.jp-Notebook {max-width:1080px;margin:auto;padding:24px}
.jp-MarkdownOutput {font-size:17px;line-height:1.85}
.jp-MarkdownOutput h2 {font-size:25px;margin-top:1.4em}
.jp-MarkdownOutput h3 {font-size:21px}
.jp-MarkdownOutput img {max-width:100%;height:auto;display:block;margin:18px auto}
.jp-MarkdownOutput details {margin:10px 0;padding:7px 12px;border:1px solid #d5e0e6;border-radius:6px}
.jp-MarkdownOutput summary {cursor:pointer;font-size:inherit;font-weight:600}
.jp-MarkdownOutput details p {margin:12px 0 4px}
.jp-MarkdownOutput table {font-size:16px;line-height:1.7;display:block;overflow-x:auto}
.jp-MarkdownOutput .MathJax_Display {max-width:100%;overflow-x:auto;overflow-y:hidden;padding:6px 0}
.jp-InputArea-editor {overflow-x:auto}
@media(max-width:650px) {
 .jp-Notebook {padding:10px 4px}
 .jp-MarkdownOutput {font-size:16px}
 .jp-MarkdownOutput h2 {font-size:22px}
}
</style>
"""
    html = html.replace("</head>", style + "</head>")
    target = ROOT / "阅读预览.html"
    target.write_text(html, encoding="utf-8")
    return target

if __name__ == "__main__":
    print(build())
