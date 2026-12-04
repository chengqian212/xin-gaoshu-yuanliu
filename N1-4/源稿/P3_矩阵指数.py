b = 10.0  # 0 至 1000；再试 0、1000
v = np.array([0.,1.])  # 再试 [1.,0.]；两个有限实数
if not 0<=b<=1000 or v.shape!=(2,) or not np.isfinite(v).all():
    raise ValueError('请按题面设置 b 与二维向量 v。')
A=np.array([[1.,b],[0.,-1.]])
exact=np.array([[math.e,b*(math.e-1/math.e)/2],[0.,1/math.e]])
rows=[]
for n in [4,16,64,256,1024]:
    approx=np.linalg.matrix_power(np.eye(2)+A/n,n)
    error=float(np.max(abs(approx-exact)))
    rows.append((n,error,error/np.max(abs(exact)),*(approx@v)))
table(['步数','最大元素绝对误差','相对对照量','第一个输出','第二个输出'],rows)
