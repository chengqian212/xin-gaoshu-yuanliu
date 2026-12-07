m = 8
integer(m,2,128)
rows = []
for name,p in [('均匀细分',np.linspace(0,1,m+2)),('只细分左半边',np.r_[np.linspace(0,.5,m+1),1])]:
    lo,hi = bounds_x2(p)
    rows.append((name,len(p)-1,float(np.diff(p).max()),hi-lo))
table(['分法','段数','最大宽度','上下界差'],rows)
