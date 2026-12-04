x = 0.8  # 弧度，0.02 至 1.2；再试 0.4、0.1
if not .02<=x<=1.2:raise ValueError('x 请选 0.02 至 1.2 弧度。')
table(['角 / 弧度','cos(x)','BC / 弧','整弦 / 弧','上界'],
      [(t,np.cos(t),float(sinc(t)),float(sinc(t/2)),1) for t in [x,x/2,x/4]])
