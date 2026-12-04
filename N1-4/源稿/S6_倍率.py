scale = 1.0  # 0.1 至 1；再试 0.1
answer_A = None
answer_B = None
if not .1<=scale<=1:raise ValueError('scale 请选 0.1 至 1。')
xs=scale*np.array([.1,.01,.001,-.1,-.01,-.001])
A=np.sin(2*xs)/np.sin(5*xs)
B=np.exp(2/xs*np.log1p(-3*xs))
table(['x','A 正弦比值','B 指数式'],list(zip(xs,A,B)))
numeric_check('1-4-C2',answer_A,2/5)
numeric_check('1-4-C3',answer_B,math.exp(-6))
