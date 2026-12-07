n = 8
integer(n,2,2000)  # 再试100、1000
widths = np.diff(np.linspace(0,1,n+1))
table(['段数','全选有理数','全选无理数','差'],
      [(n,float(np.ones(n)@widths),float(np.zeros(n)@widths),float(widths.sum()))])
print('计算机存储的sqrt(2)近似值等于分数',Fraction(float(np.sqrt(2))))
