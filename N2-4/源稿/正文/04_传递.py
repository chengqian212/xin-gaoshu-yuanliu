chain_a = 1.0    # 可改
chain_h = 0.01 # 可改
valid(chain_a,-2,2,'chain_a');valid(chain_h,-.1,.1,'chain_h')
u0=chain_a**2
rows=[]
for step in [chain_h,chain_h/2,-chain_h]:
    du=2*chain_a*step;delta_u=du+step**2
    via=3*u0**2*du;direct=6*chain_a**5*step
    actual=sum(math.comb(6,k)*chain_a**(6-k)*step**k for k in range(1,7))
    rows.append((step,du,delta_u,via,direct,3*u0**2*delta_u,actual))
table(['h','du','Δu','逐层dy','合成dy','传Δu所得值','真实Δy'],rows)
