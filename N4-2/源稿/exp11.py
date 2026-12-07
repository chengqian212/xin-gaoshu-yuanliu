target = 'gaussian'  # 再试 'weighted'
if target not in ('gaussian','weighted'):
    raise ValueError("target 请填 'gaussian' 或 'weighted'")
integrand=sp.exp(-x*x) if target=='gaussian' else x*sp.exp(-x*x)
ordinary=sp.Integral(integrand,x)
default=sp.integrate(integrand,x)
try:
    special=sp.integrate(integrand,x,risch=True)
    verdict='非初等性判定' if special.has(NonElementaryIntegral) else '给出表达式，仍须求导核查'
except NotImplementedError:
    special=None; verdict='当前实现尚未完成判定'
for label,result in [('普通未求值对象',ordinary),('默认积分',default),('专门算法',special)]:
    print(label,type(result).__name__); display(result)
print(verdict)
