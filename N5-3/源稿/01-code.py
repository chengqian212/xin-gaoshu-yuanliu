Rmax = 16  # 再改为 64
assert Rmax in [8,16,32,64]
Rs=np.geomspace(1,Rmax,100)
V=math.pi*(1-1/Rs)
# u=ln x 后，侧面积除以 2π 等于下列有限积分
S=np.array([2*math.pi*quad(lambda u: np.sqrt(1+np.exp(-4*u)),0,np.log(r))[0] for r in Rs])
fig,ax=plt.subplots()
ax.semilogx(Rs,V/math.pi,label='截断体积 / π')
ax.semilogx(Rs,S/(2*math.pi),label='截断侧面积 / (2π)')
ax.set(xlabel='截断位置 R',ylabel='归一化数值');ax.legend();plt.show()
table(['R','体积 / π','侧面积 / (2π)'],
      [(int(r),f'{1-1/r:.6f}',f'{quad(lambda u:np.sqrt(1+np.exp(-4*u)),0,np.log(r))[0]:.6f}') for r in [2,4,8,Rmax]])
