# 前沿P1可选；不计入正文六个实验。
h_values = [.49,.5,.51]
rows = []
for h in h_values:
    _,ref = simulate((1.5,3.),T=h,h=h,method="reference")
    for method in ["euler","split"]:
        _,z = simulate((1.5,3.),T=h,h=h,method=method)
        rows.append([method,h,*z[-1],bool(np.all(z[-1]>0)),np.linalg.norm(z[-1]-ref[-1])])
display(table(rows,columns=["方法","步长","下一步兔量","下一步狐量","两者均正","状态误差"]))
