import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from IPython.display import display, HTML
import html

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'figure.figsize':(10,3.8)})
BLUE, ORANGE = '#167d9a', '#c56837'

def table(rows, headers):
    def fmt(v):
        return f'{v:.5f}' if isinstance(v,(float,np.floating)) else str(v)
    cells=lambda r,tag: ''.join(f'<{tag}>'+html.escape(fmt(v))+f'</{tag}>' for v in r)
    display(HTML('<table><thead><tr>'+cells(headers,'th')+'</tr></thead><tbody>'+
                 ''.join('<tr>'+cells(r,'td')+'</tr>' for r in rows)+'</tbody></table>'))

def lv(t,z,q=0.,p=(1.,1.,1.,1.)):
    a,b,c,d=p; x,y=z
    return np.array([x*(a-b*y-q), y*(-c+d*x-q)])

def euler(T=1.,h=.01,z0=(1.5,.5)):
    if not (0<h<=T<=20) or np.any(np.asarray(z0)<=0):
        raise ValueError('请使用正初始数量及0<h≤T≤20。')
    n=int(np.ceil(T/h)); t=np.linspace(0,T,n+1);z=np.empty((n+1,2));z[0]=z0
    for i,dt in enumerate(np.diff(t)):
        z[i+1]=z[i]+dt*lv(t[i],z[i])
        if np.any(z[i+1]<=0):raise ValueError('步长过大产生非正数量，请缩小h。')
    return t,z

def fishing(q=0.,T=20.,h=.01,z0=(1.5,.5),rtol=1e-10):
    if not (0<=q<1 and 0<h<=T<=200):
        raise ValueError('本演示使用0≤q<1及0<h≤T≤200。')
    t=np.linspace(0,T,int(np.ceil(T/h))+1)
    # 猎物从平衡值下方向上穿过时标记一次，下一次同向穿过才是一整轮。
    def crossing(t,z):return z[0]-(1+q)
    crossing.direction=1
    sol=solve_ivp(lambda t,z:lv(t,z,q),[0,T],z0,t_eval=t,
                  dense_output=True,events=crossing,rtol=rtol,atol=rtol*.01,method='DOP853')
    if not sol.success:raise RuntimeError(sol.message)
    if np.max(np.abs(lv(0,z0,q)))<1e-12:
        return t,sol.y.T,np.asarray(z0),None
    edges=sol.t_events[0]
    if len(edges)<2:return t,sol.y.T,None,None
    a,b=edges[:2];sample=sol.sol(np.linspace(a,b,4001)).T
    mean=(sample[0]/2+sample[-1]/2+sample[1:-1].sum(axis=0))/4000
    return t,sol.y.T,mean,(float(a),float(b))

def timeplot(t,z,title='数量随时间变化',marker=None):
    fig,ax=plt.subplots();ax.plot(t,z[:,0],color=BLUE,label='兔子 / 猎物')
    ax.plot(t,z[:,1],color=ORANGE,label='狐狸 / 捕食者')
    if marker is not None:ax.axvline(marker,color='#687977',ls='--')
    ax.set(xlabel='时间（年）',ylabel='数量（百只）',title=title);ax.legend();fig.tight_layout();plt.show()
