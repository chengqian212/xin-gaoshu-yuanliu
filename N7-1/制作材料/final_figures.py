"""当前教材的数学示意图。所有关系由坐标和公式生成，不用历史照片。"""
from pathlib import Path
import math, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Arc
from PIL import Image, ImageOps, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'图示'
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'font.size':13,'axes.unicode_minus':False,
                     'mathtext.fontset':'stix','savefig.facecolor':'white'})
B,O,K,G='#176c83','#b96b25','#233e49','#b8c6cb'
saved=[]
ONLY=set()
def base(title, size=(9.4,4.4)):
    fig,ax=plt.subplots(figsize=size,layout='constrained');ax.set_title(title,pad=13,color=K)
    ax.grid(alpha=.16);return fig,ax
def done(fig,name):
    if ONLY and name not in ONLY:
        plt.close(fig)
        return
    path=OUT/f'F7-1-{name}.png';fig.savefig(path,dpi=170);plt.close(fig);saved.append(path)
def arrow(ax,start,end,label='',color=O,offset=(.03,.03)):
    ax.add_patch(FancyArrowPatch(start,end,arrowstyle='->',mutation_scale=17,lw=2,color=color))
    if label:ax.text(end[0]+offset[0],end[1]+offset[1],label,color=color)
def curve(x,a=1):return a*(np.cosh(x/a)-1)
def box(ax,xy,w,h,text,color=B):
    ax.add_patch(Rectangle(xy,w,h,fill=False,ec=color,lw=1.7));ax.text(xy[0]+w/2,xy[1]+h/2,text,ha='center',va='center',color=K,linespacing=1.7)
def diagram(title,labels,name):
    fig,ax=base(title);ax.axis('off');ax.set(xlim=(0,10),ylim=(0,3))
    width=8.8/len(labels)
    for i,label in enumerate(labels):
        x=.25+i*(9.5/len(labels));box(ax,(x,.8),width,1.4,label)
        if i<len(labels)-1:arrow(ax,(x+width,1.5),(x+9.5/len(labels)-.05,1.5),color=O)
    done(fig,name)

def make():
    OUT.mkdir(exist_ok=True)
    x=np.linspace(-1,1,401);y=curve(x)-curve(1)
    fig,ax=base('两枚同高钉子之间的静止链条');ax.plot(x,y,c=B,lw=3)
    ax.scatter([-1,1],[0,0],c=K,s=65);ax.scatter([0],[-curve(1)],c=O)
    ax.annotate('最低点',(0,-curve(1)),(.25,-.67),arrowprops={'arrowstyle':'->'})
    ax.set(xlabel='水平位置 x / m',ylabel='高度 y / m',ylim=(-.8,.22));done(fig,'opening')

    fig,ax=base('链条描点与抛物线的同尺度比较');ax.plot(x,y,c=B,lw=2,label='链条描线')
    ax.plot(x,.54*(x*x-1),'--',c=O,label='用于叠放比较的抛物线')
    samples=np.array([-.85,-.45,0,.45,.85]);ax.scatter(samples,curve(samples)-curve(1),c=B,s=28)
    for s in samples:ax.axvline(s,ls=':',color=G,lw=1)
    ax.set(xlabel='同一水平位置 / m',ylabel='描图高度 / m');ax.legend();done(fig,'outline')

    fig,ax=base('实际链长与水平投影');t=np.linspace(0,2,201)
    ax.plot(t,.1*np.sin(np.pi*t/2)+.7,c=B,lw=3,label='链段甲')
    ax.plot(t,.8*np.sin(np.pi*t/2)+1.4,c=O,lw=3,label='链段乙')
    ax.plot([0,2],[.1,.1],'k--');ax.text(1,.16,'相同的水平投影',ha='center')
    ax.set(xlabel='水平位置 / m',ylabel='两段链分开放置示意',ylim=(0,2.6));ax.legend();done(fig,'weight')

    fig,ax=base('从最低点截出一段链条');t=np.linspace(0,1.2,201);p=(1.2,float(curve(1.2)))
    ax.plot(t,curve(t),c=B,lw=3);ax.scatter([0,p[0]],[0,p[1]],c=K)
    ax.text(-.08,-.17,'O',color=K);ax.text(p[0]-.17,p[1]+.1,'P',color=K)
    arrow(ax,(0,0),(-.4,0),'$H$')
    delta=np.array([.4,.4*np.sinh(1.2)]);arrow(ax,p,np.array(p)+delta,'$T$')
    cx=1.2-(np.cosh(1.2)-1)/np.sinh(1.2)
    cy=(.6+.25*np.sinh(2.4)-np.sinh(1.2))/np.sinh(1.2)
    arrow(ax,(cx,cy),(cx,cy-delta[1]),'$ws$')
    ax.plot([p[0],p[0]+.4,p[0]+.4],[p[1],p[1],p[1]+delta[1]],':',color=G)
    ax.text(p[0]+.12,p[1]-.12,'$H$');ax.text(p[0]+.43,p[1]+.2,'$ws$')
    ax.add_patch(Arc(p,.4,.4,theta1=0,theta2=np.degrees(np.arctan(np.sinh(1.2)))))
    ax.text(p[0]+.22,p[1]+.1,r'$\theta$');ax.text(.05,.58,'实际链长 $s$',color=B)
    ax.set(xlim=(-.8,2),ylim=(-.65,1.7),aspect='equal',xlabel='x / m',ylabel='y / m');done(fig,'force')

    fig,ax=base('短弦、水平变化与竖直变化');t=np.linspace(0,1.5,200)
    ax.plot(t,curve(t),c=B,label='光滑曲线');xx=np.array([.45,.95]);yy=curve(xx)
    ax.plot(xx,yy,c=O,lw=3,label='短弦');ax.plot([xx[0],xx[1],xx[1]],[yy[0],yy[0],yy[1]],':',color=K)
    ax.text(.63,yy[0]-.12,r'$\Delta x$');ax.text(.98,(yy[0]+yy[1])/2,r'$\Delta y$')
    ax.text(.05,1.3,r'$\sqrt{(\Delta x)^2+(\Delta y)^2}$',color=O)
    ax.set(aspect='equal',xlabel='x / m',ylabel='y / m');ax.legend(loc='lower right');done(fig,'chord')

    fig,ax=base('两组指数高度取平均得到曲线上的点');t=np.linspace(-1,1,250)
    ax.plot(t,np.exp(t),'--',c=O,label=r'$e^t$');ax.plot(t,np.exp(-t),':',c=K,label=r'$e^{-t}$')
    ax.plot(t,np.cosh(t),c=B,lw=2.8,label=r'$\frac{e^t+e^{-t}}{2}$')
    for s in [-math.log(2),0,math.log(2)]:
        ax.scatter([s],[math.cosh(s)],color=B);ax.plot([s,s],[math.exp(-s),math.exp(s)],c=G,lw=1)
    ax.set(xlabel='无量纲位置 t',ylabel='无量纲高度');ax.legend(ncol=3,loc='upper center');done(fig,'history')
    diagram('先求斜率，再由斜率求高度',[
        '受力方程\n'+r'$y^{\prime\prime}=\frac{1}{a}\sqrt{1+(y^\prime)^2}$',
        '令 '+r'$p=y^\prime$'+'\n分离变量求斜率',
        '累计斜率\n最低点高度定为0'], 'integrate')
    diagram('函数代入方程时的对应关系',[
        '悬链线函数\n'+r'$y=a(\cosh\frac{x}{a}-1)$',
        '求出两阶导数\n'+r'$y^\prime,\ y^{\prime\prime}$',
        '比较方程两边\n利用 '+r'$\cosh^2t-\sinh^2t=1$'], 'solution')

    fig,ax=base('相同最低点与高度差的读法');t=np.linspace(-1,1,201)
    ax.plot(t,curve(t),c=B,label='悬链线');ax.plot(t,t*t/2,'--',c=O,label='抛物线')
    ax.axvline(.8,ls=':',color=G);ax.scatter([0],[0],c=K)
    ax.annotate('同一位置比较高度',(.8,float(curve(.8))),(.05,.55),arrowprops={'arrowstyle':'->'})
    ax.set(xlabel='x / m',ylabel='y / m');ax.legend();done(fig,'approx')
    fig,axes=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    t=np.linspace(-1,1,201)
    for ax in axes:ax.plot(t,curve(t),c=B);ax.plot(t,t*t/2,'--',c=O);ax.set(xlabel='x / m',ylabel='y / m');ax.grid(alpha=.15)
    axes[0].scatter([0],[0],c=K,s=55);axes[0].set_title('在最低点检查')
    axes[1].scatter([-.8,.8],curve(np.array([-.8,.8])),c=K,s=55);axes[1].set_title('在两侧相同位置检查')
    fig.suptitle('外形比较之后，再检查平衡方程');done(fig,'residual')
    diagram('悬链线问题的历史节点与现代讲解',[
        '1638 伽利略\n《两门新科学》\n挂链描线 [H1]',
        '1690 伯努利征题\n《学艺》提问\n精确形状 [H2]',
        '1691 三份解答\n莱布尼茨曲线构造\n指数半和 [H2/H3]',
        '现代数学表达\n受力→微分方程\n求解与条件 [A2]'], 'genealogy')

    fig,ax=base('竖直平移前后的高度与斜率');t=np.linspace(-1,1,201)
    for shift,c in [(0,B),(1,O)]:
        ax.plot(t,curve(t)+shift,c=c,label=f'上移 {shift} m');pos=.5
        tx=np.array([.25,.75]);ax.plot(tx,curve(pos)+shift+np.sinh(pos)*(tx-pos),c=c,lw=2)
    ax.set(xlabel='x / m',ylabel='y / m');ax.legend();done(fig,'shift')
    fig,ax=base('曲线族与指定位置的初值');t=np.linspace(-1.7,1.7,250)
    for b,c in [(-.7,0),(.7,0),(0,-1)]:ax.plot(t,np.cosh(t-b)+c,label=fr'$b={b},\ c={c}$')
    ax.axvline(0,c=K,ls=':');ax.scatter([0],[0],c=K);ax.text(.1,.12,r'$y(0)=0,\ y^\prime(0)=0$')
    ax.set(xlabel='x / m',ylabel='y / m',ylim=(-.1,3));ax.legend();done(fig,'conditions')
    fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
    for ax,weight in zip(axes,[1,2]):
        if weight==1:ax.plot(x,y,c=B,lw=2.5)
        else:ax.text(0,-.3,'链长相同\n形状待判断',ha='center',va='center',color=O)
        ax.scatter([-1,1],[0,0],c=K)
        ax.set(title=f'每米重量 {weight} 牛每米',xlabel='x / m',ylabel='y / m',ylim=(-.75,.15));ax.grid(alpha=.15)
    fig.suptitle('同样的支点和链长，只改变每米重量');done(fig,'fixed')
    fig,ax=base('挂链条页面中的三个长度');ax.plot(x,y,c=B,lw=3);ax.scatter([-1,1],[0,0],c=K)
    ax.plot([0,1],[.12,.12],c=O);ax.text(.5,.17,r'半跨 $d$',ha='center')
    ax.plot([0,0],[0,-curve(1)],'--',c=O);ax.text(.07,-.25,'下垂量')
    ax.text(-.8,-.35,r'沿链累计总长 $L$',color=B)
    ax.set(xlim=(-1.2,1.2),ylim=(-.75,.4),xlabel='x / m',ylabel='y / m');done(fig,'release')
    fig,ax=base('相同支点下比较不同链长');t=np.linspace(-1,1,201)
    for length in [2.1,2.4,3.0]:
        lo,hi=0.0,4.0
        for _ in range(70):
            mid=(lo+hi)/2
            if np.sinh(mid)/mid<length/2:lo=mid
            else:hi=mid
        aa=1/((lo+hi)/2)
        ax.plot(t,curve(t,aa)-curve(1,aa),label=fr'$L={length:.1f}$ m')
    ax.plot([-1,1],[0,0],'k:',label='两钉直线距离 2 m');ax.scatter([-1,1],[0,0],c=K)
    ax.set(xlabel='x / m',ylabel='y / m');ax.legend();done(fig,'length')
    fig,ax=base('同一射线上的比值与短切线');ax.plot([0,2.5],[0,2.5],':',c=G)
    for q in [1,2]:
        ax.scatter([q],[q],c=B);tx=np.array([q-.18,q+.18]);ax.plot(tx,q+2*(tx-q),c=O,lw=2)
        ax.annotate(f'({q},{q})',(q,q),(q-.45,q+.25))
    ax.set(xlim=(0,2.7),ylim=(0,2.8),aspect='equal',xlabel='x',ylabel='y');done(fig,'ratio')
    diagram('比值代换把齐次方程变成分离变量',[
        r'$u=\frac{y}{x}$'+'\n'+r'$y=xu(x)$',
        r'$y^\prime=u+xu^\prime$'+'\n乘积有两项变化',
        r'$xu^\prime=1$'+'\n'+r'$du=\frac{dx}{x}$'], 'substitution')
    fig,ax=base('两个边长改变时的乘积增量');ax.axis('off');ax.set(xlim=(-.5,4.3),ylim=(-.5,3.2),aspect='equal')
    ax.add_patch(Rectangle((0,0),3,2,ec=B,fc='#e9f1f3',lw=2))
    ax.add_patch(Rectangle((3,0),.6,2,ec=O,fc='#f9eadc'));ax.add_patch(Rectangle((0,2),3,.5,ec=O,fc='#f9eadc'))
    ax.add_patch(Rectangle((3,2),.6,.5,ec=G,fc='#edf0f1'))
    ax.text(1.5,-.25,'$x$',ha='center');ax.text(-.25,1,'$u$',va='center')
    ax.text(3.3,1,r'$u\Delta x$',rotation=90,ha='center',va='center');ax.text(1.5,2.23,r'$x\Delta u$',ha='center')
    ax.text(3.55,2.8,r'$\Delta x\Delta u$',ha='center');done(fig,'product')
    diagram('从挂链条的问题到可检验的曲线',[
        '描线与比较\n提出精确形状问题',
        '受力平衡\n写出变化关系',
        '选变量、积分\n代回检查',
        '支点与链长\n选定具体曲线'], 'review')

    t=np.linspace(-1,1,201);hang=curve(t)-curve(1)
    fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
    for ax,yy,title in [(axes[0],hang,'悬挂链：两端受拉'),(axes[1],-hang,'倒置拱：两端受压')]:
        ax.plot(t,yy,c=B,lw=3);ax.scatter([-1,1],[0,0],c=K);ax.set(title=title,xlabel='水平位置',ylabel='高度',ylim=(-.75,.75));ax.grid(alpha=.1)
    fig.suptitle('挂链形状与倒置拱的对应');done(fig,'arch-intro')
    fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
    for ax,sign,title in [(axes[0],1,'链段：拉力沿链向外'),(axes[1],-1,'拱段：压力朝段内')]:
        xx=np.linspace(-.7,.7,100);yy=sign*(curve(xx)-curve(.7));ax.plot(xx,yy,c=B,lw=3)
        ax.scatter([-.7,.7],[0,0],c=K);ax.text(-.75,.45,'两端作用力\n待补画',color=O)
        arrow(ax,(0,float(yy.min())-.03),(0,float(yy.min())-.4),'重量')
        ax.set(xlim=(-1.2,1.2),ylim=(-.8,.8),title=title);ax.axis('off')
    fig.suptitle('两种构形的力方向比较');done(fig,'arch-force')
    fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
    for ax,left,title in [(axes[0],1,'两个配重相等'),(axes[1],2,'左侧配重加重：检查原形状')]:
        pts=np.array([[-1,0],[-.4,-.55],[.4,-.55],[1,0]])
        ax.plot(pts[:,0],pts[:,1],'o-',c=B)
        for q,weight in [(pts[1],left),(pts[2],1)]:
            arrow(ax,q,q+np.array([0,-.33]),f'{weight} W',offset=(.03,-.05))
        ax.set(title=title,xlim=(-1.25,1.25),ylim=(-1.15,.2));ax.axis('off')
    fig.suptitle('三段轻绳、两个节点与集中配重');done(fig,'arch-load')
    diagram('高迪悬挂模型的设计步骤（自绘示意）',[
        '悬挂线与配重\n反映预定荷载',
        '拍摄模型\n倒置照片',
        '辅助建筑构形\n仍需工程校核'], 'arch-model')

    fig,ax=base('整条链的势能由各小段累计');
    sample=np.linspace(-1,1,13);vals=curve(sample)-curve(1)
    ax.plot(sample,vals,'o-',c=B,lw=2)
    centers=(sample[:-1]+sample[1:])/2;heights=(vals[:-1]+vals[1:])/2
    ax.scatter(centers,heights,c=O,s=28,label='每一小段的中点')
    for cx,cy in zip(centers,heights):ax.plot([cx,cx],[0,cy],':',c=G)
    ax.axhline(0,c=K,lw=1);ax.text(-.9,.17,'小段重量 × 中点高度，再逐段相加',color=K)
    ax.set(xlabel='x / m',ylabel='y / m',ylim=(-.75,.4));ax.legend(loc='lower left');done(fig,'energy-intro')
    fig,ax=base('降低中间节点时，链段长度也会变化')
    for depth,c in [(.5,B),(1,O)]:ax.plot([-1,0,1],[0,-depth,0],'o-',c=c,label=f'中点高度 {-depth:g} m')
    ax.scatter([-1,1],[0,0],c=K);ax.set(xlabel='x / m',ylabel='y / m',aspect='equal');ax.legend();done(fig,'energy-length')
    ell=.2;dx=1/6;dy=np.sqrt(ell*ell-dx*dx)
    polygons=[]
    for signs in [[-1]*6+[1]*6,[-1,1]*6]:polygons.append(np.vstack(([-1,0],np.array([-1,0])+np.cumsum(np.column_stack((np.full(12,dx),np.array(signs)*dy)),axis=0))))
    polygons.append(polygons[0]*[1,1.2])
    fig,axes=plt.subplots(1,3,figsize=(11,3.8),layout='constrained',sharex=True,sharey=True)
    for ax,p,name in zip(axes,polygons,['A','B','C']):
        ax.plot(p[:,0],p[:,1],'o-',c=B,ms=3);ax.set(title=f'形状 {name}',xlabel='x / m',ylabel='y / m',ylim=(-.9,.1));ax.grid(alpha=.1)
    fig.suptitle('先比较端点和链节长度，再比较能量');done(fig,'energy-candidates')
    fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained',sharex=True,sharey=True)
    for ax,p,name in zip(axes,polygons[:2],['A','B']):
        ax.plot(p[:,0],p[:,1],'o-',c=B,ms=5,label='12节')
        mids=(p[:-1]+p[1:])/2;ax.scatter(mids[:,0],mids[:,1],c=O,marker='x',label='每节再加一个分点')
        ax.set(title=f'同一形状 {name} 的细分',xlabel='x / m',ylabel='y / m');ax.legend();ax.grid(alpha=.1)
    done(fig,'energy-refine')

    if ONLY:
        (ROOT/'制作材料/图片定向修订-v3.json').write_text(json.dumps({'revision':'2026-12-22-final-v3','files':[p.name for p in saved],'source':'制作材料/final_figures.py','only':sorted(ONLY)},ensure_ascii=False,indent=2),encoding='utf-8')
        print(f'Revised {len(saved)} selected PNGs')
        return
    # 联络图用于本轮逐张核图，不属于学生教材图片。
    for page in range(math.ceil(len(saved)/8)):
        paths=saved[page*8:(page+1)*8];sheet=Image.new('RGB',(1600,1200),'#dfe6e8')
        for i,path in enumerate(paths):
            im=Image.open(path).convert('RGB');im.thumbnail((790,275))
            tile=Image.new('RGB',(800,300),'white');tile.paste(im,((800-im.width)//2,0))
            ImageDraw.Draw(tile).text((12,280),path.stem,fill='black');sheet.paste(tile,((i%2)*800,(i//2)*300))
        sheet.save(ROOT/'制作材料'/f'核图联络-{page+1}.png')
    (ROOT/'制作材料/图片生成.json').write_text(json.dumps({'count':len(saved),'files':[p.name for p in saved],'origin':'self-drawn','source':'制作材料/final_figures.py'},ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Generated {len(saved)} PNGs and contact sheets')
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--only',nargs='+',default=[])
    ONLY=set(parser.parse_args().only)
    make()
