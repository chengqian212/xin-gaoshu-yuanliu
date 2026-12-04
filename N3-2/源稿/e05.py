case = '乘积'   # 可改为 幂、增长、根式差
max_k = 6
assert case in ['乘积','幂','增长','根式差']
assert isinstance(max_k,int) and 3 <= max_k <= 18
ks = np.unique(np.linspace(1,max_k,6).astype(int))
xs = 10.0**(-ks if case in ['乘积','幂'] else ks)
rows = []
for x in xs:
    if case == '乘积':
        original, processed = x*np.log(x), -x
        label = '变成商后的导数比'
    elif case == '幂':
        original, processed = x**x, x*np.log(x)
        label = '取对数后的量'
    elif case == '增长':
        original, processed = np.log(x)/x, 1/x
        label = '导数比'
    else:
        original = np.sqrt(x+1)-np.sqrt(x)
        processed = 1/(np.sqrt(x+1)+np.sqrt(x))
        label = '共轭变形后的值'
    rows.append((x,original,processed))
table(['x','原量',label],rows)
