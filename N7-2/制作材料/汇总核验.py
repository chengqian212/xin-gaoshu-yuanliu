from pathlib import Path
import json,base64,io,re,hashlib
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
dest=ROOT/'制作材料/验收截图'
dest.mkdir(exist_ok=True)
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',16)
nb=json.loads((ROOT/'notebook/N7-2_最速降线.ipynb').read_text(encoding='utf8'))
items=[(p.stem,Image.open(p).convert('RGB')) for p in sorted((ROOT/'图示').glob('*.png'))]
plots=[]
for cell in nb['cells']:
    for output in cell.get('outputs',[]):
        assert output['output_type']!='error',cell['id']
        if 'image/png' in output.get('data',{}):
            data=output['data']['image/png']
            if isinstance(data,list):data=''.join(data)
            plots.append((cell['id'],Image.open(io.BytesIO(base64.b64decode(data))).convert('RGB')))
for name,data in [('PNG总览',items),('计算图总览',plots)]:
    sheet=Image.new('RGB',(1500,((len(data)+2)//3)*260),'white')
    draw=ImageDraw.Draw(sheet)
    for index,(label,im) in enumerate(data):
        im.thumbnail((480,220))
        x=(index%3)*500;y=(index//3)*260
        sheet.paste(im,(x+(480-im.width)//2,y+28))
        draw.text((x+8,y+4),label,font=font,fill='black')
    sheet.save(dest/(name+'.png'))
config=json.loads((ROOT/'制作材料/构建配置.json').read_text(encoding='utf8'))
assert len(config['cells'])==len(nb['cells'])==30
for entry,cell in zip(config['cells'],nb['cells']):
    source=(ROOT/entry['path']).read_text(encoding='utf8')
    assert source==''.join(cell['source']),cell['id']
    assert entry['id']==cell['id']
codes=[c for c in nb['cells'] if c['cell_type']=='code']
assert [c['execution_count'] for c in codes]==list(range(1,12))
completion=next(c for c in nb['cells'] if c['id']=='c37')
assert '已通过 0/3，未作答 3/3' in ''.join(''.join(o.get('text','')) for o in completion['outputs'])
text='\n\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown')
(ROOT/'制作材料/学生文字核验稿.md').write_text(text,encoding='utf8')
report={'代码格数':len(codes),'代码执行次数':'1至11连续','正文关键实验':6,'错误输出':0,'默认完成统计':'0/3通过，3/3未作答','独立PNG':len(items),'Matplotlib输出图':len(plots),'当前源稿一致':True}
(ROOT/'制作材料/顺序执行核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=False))
