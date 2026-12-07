"""把当前声明的CSS/JS原样内联到三页，避免Notebook服务器沙箱阻断子资源。"""
from pathlib import Path
import re
P=Path(__file__).resolve().parents[1]
pages=['交互/H1_阻尼与返回.html','交互/H2_同频与近频.html','游戏/H3_调频对抗.html']
templates=P/'制作材料/交互源';templates.mkdir(exist_ok=True)
for rel in pages:
    target=P/rel;source=templates/(target.name+'.in')
    if not source.exists():source.write_bytes(target.read_bytes())
    text=source.read_text(encoding='utf-8')
    def style(m):return '<style>\n'+(target.parent/m[1]).read_text(encoding='utf-8')+'\n</style>'
    def script(m):return '<script>\n'+(target.parent/m[1]).read_text(encoding='utf-8')+'\n</script>'
    text=re.sub(r'<link rel="stylesheet" href="([^"]+)">',style,text)
    text=re.sub(r'<script src="([^"]+)"></script>',script,text)
    target.write_text(text,encoding='utf-8')
    print(target.name)
