n = 4  # 整数 1 至 10000；再试 12、100、10000
integer(n,1,10000,'n')
ns=np.array([n,2*n,4*n,8*n])
table(['次数 k','a_k','a_2k','次数翻倍的增量'],
      [(int(k),float(compound(k)),float(compound(2*k)),float(compound(2*k)-compound(k))) for k in ns])
