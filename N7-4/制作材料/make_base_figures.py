"""Regenerate original PNG problem diagrams; no lesson prose is assembled here."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from matplotlib.patches import FancyBboxPatch, Circle

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'图示'
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei','DejaVu Sans'],
                     'axes.unicode_minus':False,'font.size':12})
B,O='#167d9a','#c56837'
def canvas(title,wide=9,height=2.8):
    fig,ax=plt.subplots(figsize=(wide,height),layout='constrained')
    ax.set_title(title,pad=12,fontsize=15)
    return fig,ax
def finish(fig,ax,name):
    if name in {'F02b','F10','FP2_clock'}:
        plt.close(fig)
        return
    fig.savefig(OUT/(name+'.png'),dpi=180,bbox_inches='tight')
    plt.close(fig)
def boxes(name,title,labels,notes):
    fig,ax=canvas(title);ax.set(xlim=(0,10),ylim=(0,2));ax.axis('off')
    n=len(labels); xs=np.linspace(1.5,8.5,n)
    for i,(xx,lab) in enumerate(zip(xs,labels)):
        ax.add_patch(FancyBboxPatch((xx-1.35,.7),2.7,.9,boxstyle='round,pad=.08',fc='#eef6f5',ec=B))
        ax.text(xx,1.15,lab,ha='center',va='center',fontsize=12)
        if i<n-1:ax.annotate('',xy=(xs[i+1]-1.5,1.15),xytext=(xx+1.5,1.15),arrowprops={'arrowstyle':'->','color':O,'lw':2})
    ax.text(5,.22,notes,ha='center',va='center',fontsize=11)
    finish(fig,ax,name)

boxes('F00','海中数量到渔获记录，中间还有一次观察',
      ['海中猎物 800\n捕食鱼 200','共同捕捞强度\n相对捕获机会','记录中的两类渔获\n再求比例'],
      '先固定鱼群，分别改变共同强度与相对捕获机会')
boxes('F02','同一次相遇，两类种群分别记增减',
      ['兔子\n自然净增长 ax','相遇规模 xy\n损失 bxy，增益 dxy','狐狸\n无食物损失 cy'],
      'x、y 用百只计；各项变化率用百只/年计')
boxes('F02b','固定狐狸数量，比较捕食量是否一直正比于兔子数量',
      ['相遇乘积\nbxy','同样的 x、y\n改变处理时间 τ','有处理时间\nbxy / (1+τx)'],
      'τ=0、0.5、1；同一次比较保持 b 与狐狸数量不变')
fig,ax=canvas('欧拉法把当前变化率当作一小步内的常数')
ax.set(xlim=(0,1.15),ylim=(.2,1.3),xlabel='时间 t（年）',ylabel='兔子数量（示意）')
ax.plot([0,.45],[.45,.9],color=B,lw=2);ax.scatter([0,.45],[.45,.9],color=B)
ax.plot([.45,.95],[.9,1.04],color=O,lw=2);ax.scatter([.95],[1.04],color=O)
ax.plot([.45,.95],[.9,1.4],'--',color='gray')
ax.text(.03,.3,'起点');ax.text(.4,.75,'下一步重算斜率');ax.text(.65,1.19,'沿用原斜率')
finish(fig,ax,'F03')
fig,ax=canvas('两个状态都在 y=1 上，接下来会怎样？',height=3.2)
ax.set(xlim=(.2,2.7),ylim=(.2,2),xlabel='兔子 x（百只）',ylabel='狐狸 y（百只）')
ax.axvline(1,ls='--',color=B);ax.axhline(1,ls=':',color=O)
ax.scatter([1,2],[1,1],s=65,c=[B,O]);ax.text(1.03,1.1,'(1,1)');ax.text(2.03,1.1,'(2,1)')
finish(fig,ax,'F04')
fig,axs=plt.subplots(1,2,figsize=(9,3),layout='constrained')
axs[0].set(xlim=(0,8),ylim=(0,2.5),xlabel='时间（年）',ylabel='数量（百只）',title='一时刻读两个数量')
axs[0].scatter([0,0],[1.5,.5],c=[B,O]);axs[0].text(.25,1.5,'兔子');axs[0].text(.25,.5,'狐狸')
axs[1].set(xlim=(0,2.5),ylim=(0,2.5),xlabel='兔子 x（百只）',ylabel='狐狸 y（百只）',title='同一对数量记作一个点')
axs[1].axvline(1,color='gray',ls='--');axs[1].axhline(1,color='gray',ls=':');axs[1].scatter([1.5],[.5],c=B,s=65)
finish(fig,axs[0],'F05')
fig,ax=canvas('两组邻近初值与正平衡点',height=3)
ax.set(xlim=(.6,1.9),ylim=(.2,1.4),xlabel='兔子 x（百只）',ylabel='狐狸 y（百只）')
ax.scatter([1,1.5,1.55],[1,.5,.5],c=['black',B,O],s=[40,55,55]);ax.annotate('(1.5,0.5)',(1.5,.5),(1.05,.3),arrowprops={'arrowstyle':'->'})
ax.annotate('(1.55,0.5)',(1.55,.5),(1.58,.85),arrowprops={'arrowstyle':'->'});ax.text(1.03,1,'平衡 (1,1)')
finish(fig,ax,'F06')
boxes('F07','比较方法时，把初值、输出节点与终止时刻固定',
      ['步长 h\n同一初值','步长 h/2\n重算同一过程','同一时刻比较\n状态距离与 H 差'],
      '再改变终止时刻，检查误差是否随时间积累')
fig,axs=plt.subplots(1,2,figsize=(9,2.9),layout='constrained')
axs[0].axis('off');axs[0].text(.5,.8,'相同初值 x=1.5，y=3',ha='center',transform=axs[0].transAxes)
axs[0].text(.5,.5,'下一步 x = x × [1+h(1−y)]',ha='center',transform=axs[0].transAxes,color=B)
axs[0].text(.5,.18,'先找乘法因子严格为正的条件',ha='center',transform=axs[0].transAxes)
s=solve_ivp(lambda t,z:[z[0]*(1-z[1]),z[1]*(z[0]-1)],[0,7],[1.5,.5],dense_output=True,rtol=1e-11,atol=1e-13)
orbit=s.sol(np.linspace(0,7,501));pair=s.sol([0,.8])
axs[1].plot(*orbit,c='gray');axs[1].scatter(*pair[:,:1],c=B,s=60)
axs[1].set(xlabel='兔子 x',ylabel='狐狸 y',title='H是否也能约束时间位置？')
finish(fig,axs[0],'F08')
boxes('F09','两类鱼都被移走，食物关系仍会传递间接作用',
      ['猎物鱼 x\n直接移走 qx','捕食关系\n食物与捕食压力','捕食鱼 y\n直接移走 qy'],
      '保持相同单位捕捞率 q，比较正共存平衡是否存在')
fig,ax=canvas('平均时，窗口有没有完整覆盖一圈？')
u=np.linspace(0,12,600);ax.plot(u,1+.35*np.sin(2*np.pi*u/5),c=B)
ax.axvspan(1,6,alpha=.12,color=B,label='完整一圈');ax.axvspan(7,9,alpha=.18,color=O,label='不足一圈')
ax.set(xlabel='时间（示意）',ylabel='数量（示意）');ax.legend();finish(fig,ax,'F09b')
fig,ax=canvas('资源上限改变兔子的单位数量净增长率')
u=np.linspace(0,6,100)
for K,col in [(2,B),(5,O)]:ax.plot(u,1-u/K,color=col,label=f'K={K}百只')
ax.axhline(1,c='gray',ls='--',label='无资源限制');ax.axhline(0,c='gray',lw=.7)
ax.set(xlabel='兔子 x（百只）',ylabel='没有狐狸时的单位数量增长率（1/年）');ax.legend();finish(fig,ax,'F10')
boxes('FP1','把同时变化拆成两个可单独计算的子过程',
      ['冻结狐狸 y\n兔子按指数变化','得到新的兔子 x\n用它更新狐狸','合成一小步\n再核对状态误差'],
      '本节讨论无噪声特例；研究论文还处理随机项与收敛条件')

def groups(name,cluster=False):
    fig,ax=canvas('相同平均事件率，比较独立个体与共同事件组')
    ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
    for row,N in enumerate([40,400]):
        xs=np.tile(np.linspace(1,9,20),2);ys=np.repeat([.6+row*1.4,.95+row*1.4],20)
        ax.scatter(xs,ys,s=28,c=B)
        ax.text(.2,.8+row*1.4,f'N={N}',rotation=90,va='center')
        if cluster:
            for j in range(0,20,5):
                ax.add_patch(FancyBboxPatch((.85+j*8/19,.4+row*1.4),2, .8,boxstyle='round,pad=.04',fc='none',ec=O))
    ax.text(5,2.85,'每个点代表个体或一批个体，组框表示共同事件',ha='center',fontsize=10)
    finish(fig,ax,name)
groups('FP2');groups('FP2_groups',True)
fig,ax=canvas('繁殖事件分散还是集中，也会改变时间结构')
ax.set(xlim=(0,10),ylim=(0,2.5),xlabel='时间（示意）',yticks=[.5,1.8],yticklabels=['分散事件','集中时段'])
for u in [.2,1.1,1.7,2.9,4.3,5.2,6.8,8.2,9.4]:ax.vlines(u,.25,.75,color=B)
for u in [1.8,1.9,2,2.1,4.8,4.9,5,5.1,7.8,7.9,8]:ax.vlines(u,1.55,2.05,color=O)
finish(fig,ax,'FP2_clock')
fig,ax=canvas('有限的数量快照，能约束哪些参数？')
ax.set(xlim=(-.2,8.5),ylim=(0,2.8),xlabel='观测时间（年）',ylabel='数量（百只）')
ax.scatter([0,1,2,3,4],[1.5,1.9,1.7,1.1,.6],c=B,label='兔子示意记录')
ax.scatter([0,1,2,3,4],[.5,.9,1.6,1.9,1.4],c=O,marker='s',label='狐狸示意记录')
ax.axvspan(4.1,8.5,alpha=.08,color='gray');ax.text(5.1,2.35,'后续尚未观测');ax.legend(fontsize=9)
finish(fig,ax,'FP3')
fig,ax=canvas('用没有参加拟合的时刻检查预测')
ax.set(xlim=(0,9),ylim=(0,1));ax.axis('off');ax.hlines(.5,0,8,color='gray')
ax.scatter([0,1,2,3,4],[.5]*5,c=B,s=60);ax.scatter([8],[.5],c=O,s=80)
ax.text(2,.75,'0至4年用于比较候选参数',ha='center');ax.text(8,.75,'第8年另作检验',ha='center')
ax.text(2,.2,'相同观测记录',ha='center');ax.text(8,.2,'候选预测是否仍接近？',ha='center')
finish(fig,ax,'FP3_holdout')

fig,ax=canvas('问题、尝试、文献与现代形式',height=4.2)
ax.set(xlim=(0,10),ylim=(0,4));ax.axis('off')
entries=[('1920  Lotka','Analytical Note on Certain Rhythmic\nRelations in Organic Systems','把生物相互作用写成变化率'),
         ('1926  Volterra','Fluctuations in the Abundance of a Species\nconsidered Mathematically','渔业问题、周期与均值'),
         ('现代教学重述','联立初值问题与相图','分清平衡、守恒与观察机制'),
         ('2024 至 2026  三张前沿卡','随机事件、分步法与参数识别','改变计算或观测条件，再检查结论')]
for i,(date,title,note) in enumerate(entries):
    yy=3.55-i*.95
    ax.text(.2,yy,date,c=B,fontsize=12,va='center')
    ax.text(3.3,yy+.15,title,fontsize=9.5,va='center')
    ax.text(3.3,yy-.28,note,fontsize=11,va='center')
    if i<3:ax.plot([.6,.6],[yy-.3,yy-.6],c='gray')
finish(fig,ax,'F11_谱系')
print('PNG figures',len(list(OUT.glob('*.png'))))
