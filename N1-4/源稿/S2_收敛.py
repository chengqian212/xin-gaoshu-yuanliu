n = 4  # 整数 2 至 20；再试 2、8、20
integer(n,2,20,'n')
tn,tn1=terms(n),terms(n+1)
table(['项号 k','n 的对应项','n+1 的对应项','1/k! 上界'],
      [(k,tn[k],tn1[k],1/math.factorial(k)) for k in range(n+1)])
print('新增末项',tn1[-1])
table(['a_n','a_(n+1)','阶乘倒数给出的上界','共同上界'],
      [(tn.sum(),tn1.sum(),sum(1/math.factorial(k) for k in range(n+1)),3)])
