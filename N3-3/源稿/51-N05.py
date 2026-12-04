side, powers = 1, [1, 3, 5, 8, 10]
if type(side) is not int or side not in [-1, 1]: raise ValueError('side 只能为1或-1')
if not isinstance(powers, list) or not powers or any(type(k) is not int or not 1 <= k <= 10 for k in powers):
    raise ValueError('powers 请填1至10的非空整数列表')
rows = []
for k in powers:
    x = side*10.0**(-k)
    hx = mp.mpf(side)*mp.power(10, -k)
    rows.append((x, (math.sin(x)-x)/x**3, -1/6+x*x/120,
                 mp.nstr((mp.sin(hx)-hx)/hx**3, 15)))
table(['x', '直接相减后相除', '先约去低阶项', '70位计算核对'], rows)
