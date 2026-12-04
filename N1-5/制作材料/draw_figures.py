"""Regenerate the explanatory figures using Matplotlib."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'图示'; OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':12,'figure.dpi':150})
def frame(n=2):
    fig,axs=plt.subplots(1,n,figsize=(10,3.25),squeeze=False)
    for ax in axs[0]:
        ax.axhline(0,color='#aab2bd',lw=.7);ax.axvline(0,color='#aab2bd',lw=.7)
        ax.grid(alpha=.18);ax.set_xlabel('输入 x');ax.set_ylabel('输出')
    return fig,axs[0]
def save(fig,name):
    fig.tight_layout();fig.savefig(OUT/(name+'.png'),bbox_inches='tight');plt.close(fig)
x=np.linspace(-2,2,600)
fig,ax=frame();ax[0].plot(x,x,label='y=x');ax[0].plot(x,np.ones_like(x),label='y=1');ax[0].legend();ax[0].set_title('同一方程的两个组成部分')
ax[1].plot(x,abs(x));ax[1].set_title('同一个函数的不同写法');ax[1].text(-1.8,1.55,r'$|x|=\sqrt{x^2}$');save(fig,'part1')
fig,ax=frame()
for a,ends,title in zip(ax,[[(1,-1),(2,2)],[(-1,-1),(1,1)]],['x²−2 的两个端点','阶跃函数的两个端点']):
    a.axvspan(ends[0][0],ends[1][0],alpha=.08);a.scatter(*zip(*ends),s=60);a.set_title(title);a.set_ylim(-1.5,2.5);a.text(sum(p[0] for p in ends)/2,.4,'中间怎样变化？',ha='center')
save(fig,'part2')
fig,ax=frame();xx=np.linspace(.6,1.5,100);ax[0].plot(xx,xx**2);ax[0].plot([1,1.2,1.2],[1,1,1.44],'o--');ax[0].text(1.03,.88,'Δx=h');ax[0].text(1.22,1.2,'Δy');ax[0].set_title('平方函数在 1 处的增量')
l=np.linspace(-.7,0,100,endpoint=False);r=np.linspace(.001,.7,100);ax[1].plot(l,l+1);ax[1].plot(r,r*r+1);ax[1].scatter([0],[1],s=80,facecolors='white',edgecolors='C0',zorder=5);ax[1].scatter([0],[2],s=50,c='C3');ax[1].text(.03,2,'r(0)=2');ax[1].text(.03,.9,'p(0)=1');ax[1].set_title('附近相同，点值不同');save(fig,'part3')
fig,ax=frame(1);a=ax[0];xx=np.linspace(.6,1.4,300);a.plot(xx,xx**2);a.axhspan(.7,1.3,alpha=.2,color='C2');a.axhline(1,ls='--',color='gray');a.scatter([1],[1]);a.text(.62,1.34,'允许输出误差 ε=0.3');a.text(1.04,.55,'输入范围 δ 该选多大？');save(fig,'error-band')
fig,axes=plt.subplots(2,2,figsize=(10,5.2));ll=np.linspace(-1,-.004,1500);rr=-ll[::-1]
for a,title in zip(axes.flat,['可去型　附近趋于同一值','跳跃型　两侧趋于不同值','无穷型　附近无界','振荡型　有界仍无极限']):
    a.axhline(0,color='gray',lw=.6);a.axvline(0,color='gray',lw=.6);a.set_title(title);a.grid(alpha=.15)
a=axes[0,0];a.plot(ll,ll+1);a.plot(rr,rr*rr+1);a.scatter([0],[1],facecolors='white',edgecolors='C0',zorder=5);a.scatter([0],[2],c='C3')
a=axes[0,1];a.plot(ll,-np.ones_like(ll));a.plot(rr,np.ones_like(rr));a.scatter([0],[1],c='C0');a.scatter([0],[-1],facecolors='white',edgecolors='C0')
a=axes[1,0];a.plot(ll,1/ll);a.plot(rr,1/rr);a.set_ylim(-8,8)
a=axes[1,1];a.plot(ll,np.sin(1/ll),lw=.8);a.plot(rr,np.sin(1/rr),lw=.8);save(fig,'part4')
fig,ax=frame(1);a=ax[0];fr=sorted({Fraction(p,q) for q in range(2,13) for p in range(1,q)});a.vlines([float(r) for r in fr],0,[1/r.denominator for r in fr],lw=1);a.scatter([float(r) for r in fr],[1/r.denominator for r in fr],s=12);a.axhline(.2,color='C3',ls='--',label='误差线 ε=0.2');a.axvline(2**.5/2,color='C2',ls=':',label='目标 a=√2/2');a.set_xlim(0,1);a.set_ylim(0,.55);a.set_title('只画最简分母不超过 12 的点，竖线仅定位');a.legend();save(fig,'part5')
fig,ax=frame();xx=np.linspace(-.5,3.6,300);ax[0].plot(xx,np.sin(xx),label='sin x');ax[0].axvspan(0,np.pi,color='C2',alpha=.1);ax[0].set_title('ln(sin x) 先要求 sin x>0');ax[0].legend();ll=np.linspace(-1,0,100);rr=np.linspace(0,1,100);ax[1].plot(ll,np.exp(ll));ax[1].plot(rr,1.6+rr);ax[1].scatter([0],[1],facecolors='white',edgecolors='C0',zorder=4);ax[1].scatter([0],[1.6],c='C1');ax[1].set_title('分段函数的两段能否接上？');save(fig,'part6')
# Frontier figures share their own compact, reproducible source.
import runpy
runpy.run_path(str(ROOT/'制作材料'/'draw_frontier.py'), run_name='__main__')
