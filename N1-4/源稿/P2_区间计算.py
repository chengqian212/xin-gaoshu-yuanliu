m = 4  # 整数 1 至 12；再试 6、10
integer(m,1,12,'m')
left=sum(Fraction(1,math.factorial(k)) for k in range(m+1))
width=Fraction(2,math.factorial(m+1))
print('精确下界',left,'精确上界',left+width,'精确宽度',width)
table(['下端点的小数近似','上端点的小数近似','宽度的小数近似'],
      [(float(left),float(left+width),float(width))])
