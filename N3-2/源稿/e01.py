side = 1       # 改成-1，检查另一侧
h0 = 0.01      # 允许0.001至0.05
answer_c1 = None
assert side in (-1,1) and 0.001 <= h0 <= 0.05
hs = side*h0/np.array([1,2,5,10])
rows = []
for h in hs:
    x = 1+h
    f = np.sqrt(2*x-x**4)-np.cbrt(x)
    g = 1-x**0.75
    rows.append((h,f/h,g/h,f/g))
table(['h','分子变化率 f/h','分母变化率 g/h','原比值 f/g'],rows)
check('3-2-C1',answer_c1,16/9)
