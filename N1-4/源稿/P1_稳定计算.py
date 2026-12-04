max_power = 18  # 整数 8 至 20；再试 12、20
integer(max_power,8,20,'max_power')
ns=10.0**np.arange(2,max_power+1,2)
table(['n','直接乘幂','exp(n*log1p(1/n))','机器先把底数算成 1'],
      [(n,(1+1/n)**n,float(compound(n)),bool(1+1/n==1)) for n in ns])
table(['x / 弧度','1-cos(x)','半角改写'],
      [(x,1-np.cos(x),2*np.sin(x/2)**2) for x in [1e-2,1e-6,1e-8,1e-10]])
