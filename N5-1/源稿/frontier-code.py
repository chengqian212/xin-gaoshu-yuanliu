n = 32
seed = 2026
integer(n,8,512); integer(seed,0,10000)
rng = np.random.default_rng(seed)
points = [rng.random((200,n)), (np.arange(n)+rng.random((200,n)))/n]
rows = []
for name,x in zip(['独立随机','分层随机'],points):
    estimates = np.maximum(1-np.abs(x-.3)/.01,0).mean(axis=1)
    rows.append((name,int(np.sum(estimates==0)),float(np.sqrt(np.mean((estimates-.01)**2)))))
table(['方法','漏峰次数','均方根误差'],rows)
