B = 10.0                      # 总长，厘米
A_values = [4.0,5.0]          # 厘米，均在(0,B)内
E_values = [-0.1,-0.01,0.01,0.1] # 非零增量，厘米
noise = 0.0                   # 正文保持0；前沿P2可改为1e-4，单位cm²
seed = 7                      # 随机种子，非负整数
es=np.asarray(E_values,dtype=float)
if not (np.isfinite(B) and B>0 and np.all(np.isfinite(es)) and np.all(es!=0)
        and all(0<A<B and np.all((A+es>0)&(A+es<B)) for A in A_values)
        and np.isfinite(noise) and 0<=noise<=.001 and isinstance(seed,int) and seed>=0):
    raise ValueError('须保证原分点和挪动后都在(0,B)内，增量非零，noise在0至0.001内。')
rng=np.random.default_rng(seed);rows=[]
for A in A_values:
    for E in es:
        delta=(B-2*A)*E-E**2+rng.uniform(-noise,noise)-rng.uniform(-noise,noise)
        rows.append([A,E,delta,delta/E])
table(['A / cm','E / cm','面积差 / cm²','差商 / cm'],rows)
