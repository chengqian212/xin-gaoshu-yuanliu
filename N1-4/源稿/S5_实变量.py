offset = 0.5  # 0.1 至 0.9；再试 0.1、0.9
if not .1<=offset<=.9:raise ValueError('offset 请选 0.1 至 0.9。')
ns=np.array([2,10,100,1000]);ys=ns+offset
lower=np.exp(ns*np.log1p(1/(ns+1)))
upper=np.exp((ns+1)*np.log1p(1/ns))
table(['y','下界','实数幂','上界'],list(zip(ys,lower,compound(ys),upper)))
us=np.array([.1,.01,.001,-.1,-.01,-.001])
table(['u','(1+u)^(1/u)'],[(u,np.exp(np.log1p(u)/u)) for u in us])
