tol=0.01  # 再改为 0.001
answer_R=None  # 填你推得的最小正整数
assert tol in [0.01,0.001,0.02]
print(check_cutoff(tol,answer_R))
f=lambda x:1/(x*x+np.sin(x)**2)
Rs=[10,50,100,500,1000]
rows=[]
for R in Rs:
    value=quad(f,1,R,epsabs=1e-9,limit=200)[0]
    rows.append([R,f'{value:.8f}',f'{1/R:.6f}',1/R<=tol])
table(['R','从 1 到 R 的近似积分','尾部上界','上界是否达标'],rows)
