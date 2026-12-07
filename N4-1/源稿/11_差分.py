C = 4
n = 3
if type(n) is not int or not 2<=n<=8 or not -10<=C<=10:
    raise ValueError('请使用题旁范围内的C和n')
Y = np.arange(n+1)**2+C
table(['序号','数列值','相邻增量'],
      [[k,Y[k],'' if k==0 else Y[k]-Y[k-1]] for k in range(n+1)])
print('起点',Y[0], '变化之和',np.diff(Y).sum(), '终值',Y[-1])
