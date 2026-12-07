eps = 0.1  # 再试 0.001
if not 1e-4<=eps<=.1:
    raise ValueError('eps 请在 [0.0001,0.1] 内')
H = lambda t: 2/np.sqrt(3)*np.arctan(np.tan(t/2)/np.sqrt(3))
shift = 2*np.pi/np.sqrt(3)
left, right = H(np.pi-eps), H(np.pi+eps)
print('左值、原右值、平移后右值',left,right,right+shift)
gl=np.linspace(np.pi-.7,np.pi-eps,120); gr=np.linspace(np.pi+eps,np.pi+.7,120)
plt.plot(gl,H(gl),label='左段')
plt.plot(gr,H(gr),'--',label='原右段')
plt.plot(gr,H(gr)+shift,label='接续后的右段')
plot_end('原函数值')
