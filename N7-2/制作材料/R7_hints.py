"""Compile canonical Markdown hints into native SVG disclosure controls.

Only standard SVG animate/values, vector glyphs and text are used. No JavaScript,
event-handler attributes, filter changes, or alternate reading pages.
"""
from pathlib import Path
import hashlib, html, json, re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
PATTERN = re.compile(r"<details>\s*<summary>(.*?)</summary>\s*(.*?)\s*</details>", re.S)

def digest(text):
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()

def collect():
    source = (ROOT / "源稿/R7_正文.md").read_text(encoding="utf-8")
    entries = []
    for i, match in enumerate(PATTERN.finditer(source), 1):
        cell = list(re.finditer(r"<!-- cell:([\w-]+) -->", source[:match.start()]))[-1][1]
        title, body = match.groups()
        entries.append(dict(id=f"n72h{i:02}", title=title, body=body.strip(),
                            body_sha256=digest(body), cell_id=cell,
                            local_path=f"../图示/F7-2_hint_{i:02}.png"))
    return entries

def draw():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.font_manager import FontProperties
    font = FontProperties(family="Microsoft YaHei", size=14.4)
    probe = plt.figure(figsize=(3.2, 1), dpi=100)
    probe.canvas.draw()
    renderer = probe.canvas.get_renderer()
    def width(text):
        return renderer.get_text_width_height_descent(text, font, ismath="$" in text)[0]
    entries = collect()
    for item in entries:
        body = re.sub(r"\*\*(.*?)\*\*", r"\1", item["body"])
        tokens = re.findall(r"\$[^$]+\$|.", body.replace("\n", " "), re.S)
        lines, line = [], ""
        for token in tokens:
            candidate = line + token
            if line and width(candidate) > 296:
                lines.append(line.strip())
                line = token.lstrip()
            else:
                line = candidate
        if line.strip():
            lines.append(line.strip())
        height = 22 + 34 * len(lines)
        fig = plt.figure(figsize=(3.2, height / 100), dpi=100, facecolor="white")
        for j, text in enumerate(lines):
            size = 14.4 * min(1, 296 / max(width(text), 1))
            fig.text(10 / 320, 1 - (24 + 34 * j) / height, text,
                     fontproperties=font, fontsize=size, color="#233142", va="baseline")
        target = (ROOT / "notebook" / item["local_path"]).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(target, dpi=200, facecolor="white")
        svg_target = target.with_suffix(".svg")
        fig.savefig(svg_target, format="svg", facecolor="white")
        plt.close(fig)
        item.update(width=320, height=height, lines=lines, status="drawn",
                    local_svg_path=item["local_path"].removesuffix(".png") + ".svg")
    plt.close(probe)
    manifest = {"version": "R7.7-hints", "source": "源稿/R7_正文.md",
                "entries": entries, "urls_ready": False}
    (ROOT / "制作材料/提示素材.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest

def animation(attribute, opened, closed, prefix):
    return (
        f'<animate attributeName="{attribute}" values="{opened};{opened}" '
        f'dur="0.001s" fill="freeze" begin="{prefix}open.click" />'
        f'<animate attributeName="{attribute}" values="{closed};{closed}" '
        f'dur="0.001s" fill="freeze" begin="{prefix}close.click" />'
    )

def fragment(item):
    prefix = item["id"]
    title = html.escape(item["title"], quote=True)
    url = html.escape(item["url"], quote=True)
    height = item["height"]
    vector_path = (ROOT / "notebook" / item["local_svg_path"]).resolve()
    vector = ET.fromstring(vector_path.read_text(encoding="utf-8"))
    svg_ns = "http://www.w3.org/2000/svg"
    ET.register_namespace("", svg_ns)
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    # Keep only the generated text geometry, without document metadata/global styles.
    for parent in vector.iter():
        for child in list(parent):
            if child.tag.rsplit("}", 1)[-1] in {"metadata", "style"}:
                parent.remove(child)
    ids = {e.attrib["id"]: prefix + "v" + e.attrib["id"] for e in vector.iter() if "id" in e.attrib}
    for element in vector.iter():
        for name, value in list(element.attrib.items()):
            if name == "id":
                element.set(name, ids[value])
            elif value.startswith("#") and value[1:] in ids:
                element.set(name, "#" + ids[value[1:]])
            elif "url(#" in value:
                element.set(name, re.sub(r"url\(#([^)]+)\)",
                                        lambda m: "url(#" + ids.get(m[1], m[1]) + ")", value))
    vector.attrib.update(x="10", y="42", width="96%", height=str(height),
                         preserveAspectRatio="xMinYMin meet", role="img")
    vector.set("aria-label", re.sub(r"\s+", " ", item["body"]))
    vector_markup = ET.tostring(vector, encoding="unicode")
    pieces = [
        '<div>',
        f'<svg xmlns="http://www.w3.org/2000/svg" id="{prefix}root" '
        'width="100%" height="36" role="group">',
        animation("height", str(height + 52), "36", prefix),
    ]
    for mode, visibility, arrow, opened, closed in [
        ("open", "visible", "▶", "hidden", "visible"),
        ("close", "hidden", "▼", "visible", "hidden"),
    ]:
        pieces += [
            f'<g id="{prefix}{mode}" role="button" tabindex="0" visibility="{visibility}" '
            f'aria-label="{title}：点击{"展开" if mode == "open" else "收起"}" style="cursor:pointer">',
            animation("visibility", opened, closed, prefix),
            '<rect x="1" y="1" width="98%" height="33" rx="4" '
            'fill="#f1f5f7" stroke="#b9c6ce" />',
            f'<text x="12" y="24" font-size="16" '
            f'font-family="system-ui, Microsoft YaHei, sans-serif">{arrow} {title}</text>',
            '</g>',
        ]
    pieces += [
        f'<g id="{prefix}body" visibility="hidden">',
        animation("visibility", "visible", "hidden", prefix),
        f'<a href="{url}" target="_blank" aria-label="查看此提示的清晰原图">{vector_markup}</a>',
        '</g></svg></div>',
    ]
    return "\n".join(pieces)

def adapt(source, manifest):
    entries = manifest["entries"]
    by_key = {(e["title"], e["body_sha256"]): e for e in entries}
    def replace(match):
        key = (match[1], digest(match[2]))
        if key not in by_key or not by_key[key].get("url", "").startswith("https://"):
            raise ValueError("Hint image missing or stale; regenerate and publish the current hint content.")
        return fragment(by_key[key])
    return PATTERN.sub(replace, source)

if __name__ == "__main__":
    print("绘制提示内容图：", len(draw()["entries"]))
