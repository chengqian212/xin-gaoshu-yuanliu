"""栅格化本单元保留的原版几何SVG；支持原图实际使用的基本图元。"""
from pathlib import Path
import xml.etree.ElementTree as ET
import re
import math
from itertools import groupby
from matplotlib import font_manager
from PIL import Image,ImageDraw,ImageFont,ImageColor

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'制作材料/保留的原图'
SCALE=2

def rasterize(path):
    tree=ET.parse(path);root=tree.getroot()
    x0,y0,w,h=map(float,root.get('viewBox').split())
    im=Image.new('RGBA',(round(w*SCALE),round(h*SCALE)),(255,255,255,255))
    def render(el,inherited):
        attrs=dict(inherited);attrs.update(el.attrib)
        tag=el.tag.split('}')[-1]
        if tag in {'svg','g'}:
            for child in el:render(child,attrs)
            return
        if tag=='title':return
        layer=Image.new('RGBA',im.size);draw=ImageDraw.Draw(layer)
        def num(key,default=0):return float(attrs.get(key,default))*SCALE
        def color(key,default):
            s=attrs.get(key,default)
            if s=='none':return None
            rgb=ImageColor.getrgb(s)
            opacity=float(attrs.get('opacity',1))*float(attrs.get(key+'-opacity',1))
            return (*rgb[:3],round(opacity*255))
        fill,stroke=color('fill','black'),color('stroke','none')
        width=max(1,round(num('stroke-width',1)))
        if tag=='rect':
            box=[num('x'),num('y'),num('x')+num('width'),num('y')+num('height')]
            draw.rounded_rectangle(box,radius=num('rx'),fill=fill,outline=stroke,width=width)
        elif tag in {'circle','ellipse'}:
            cx,cy=num('cx'),num('cy');rx=num('r') if tag=='circle' else num('rx');ry=num('r') if tag=='circle' else num('ry')
            draw.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=fill,outline=stroke,width=width)
        elif tag in {'polyline','polygon'}:
            values=[float(x)*SCALE for x in re.split(r'[\s,]+',attrs['points'].strip())]
            points=list(zip(values[::2],values[1::2]))
            if tag=='polygon':
                draw.polygon(points,fill=fill)
                if stroke:draw.line(points+[points[0]],fill=stroke,width=width,joint='curve')
            elif stroke:
                dash=attrs.get('stroke-dasharray','none')
                if dash=='none':draw.line(points,fill=stroke,width=width,joint='curve')
                else:
                    pattern=[float(x)*SCALE for x in re.split(r'[\s,]+',dash)]
                    index,left=0,pattern[0]
                    for p1,p2 in zip(points[:-1],points[1:]):
                        length=math.dist(p1,p2);at=0
                        while at<length:
                            step=min(left,length-at)
                            if index%2==0:
                                a=tuple(p1[j]+(p2[j]-p1[j])*at/length for j in [0,1])
                                b=tuple(p1[j]+(p2[j]-p1[j])*(at+step)/length for j in [0,1])
                                draw.line([a,b],fill=stroke,width=width)
                            at+=step;left-=step
                            if left<=1e-8:index=(index+1)%len(pattern);left=pattern[index]
        elif tag=='text':
            text=''.join(el.itertext()).replace('：',' ').replace('–','至').replace('—','至')
            bold=attrs.get('font-weight')=='bold'
            fontpath='C:/Windows/Fonts/msyhbd.ttc' if bold else 'C:/Windows/Fonts/msyh.ttc'
            latinpath=font_manager.findfont(font_manager.FontProperties(family='DejaVu Sans',weight='bold' if bold else 'normal'))
            fonts={True:ImageFont.truetype(fontpath,round(num('font-size',16))),
                   False:ImageFont.truetype(latinpath,round(num('font-size',16)))}
            runs=[(''.join(chars),fonts[is_cjk]) for is_cjk,chars in groupby(text,key=lambda ch:ord(ch)>=0x2e80)]
            total=sum(draw.textlength(s,font=f) for s,f in runs)
            shift={'middle':total/2,'end':total}.get(attrs.get('text-anchor'),0)
            left=num('x')-shift
            for s,font in runs:
                draw.text((left,num('y')),s,font=font,fill=fill,anchor='ls')
                left+=draw.textlength(s,font=font)
        else:raise ValueError('未支持图元 '+tag)
        im.alpha_composite(layer)
    render(root,{})
    im.convert('RGB').resize((round(w),round(h)),Image.Resampling.LANCZOS).save(ROOT/'图示'/path.with_suffix('.png').name)

for p in SOURCE.glob('*.svg'):rasterize(p)
print('已生成',len(list(SOURCE.glob('*.svg'))),'张原版几何PNG')
