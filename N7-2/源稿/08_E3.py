D, h1, h2, v1, v2 = 3., 1.3, 1.6, 1., 2.
if min(D, h1, h2, v1, v2) <= 0:
    raise ValueError('长度和速度都须为正。')
def F(q):
    return np.hypot(q, h1)/v1 + np.hypot(D-q, h2)/v2
def dF(q):
    return q/(v1*np.hypot(q, h1))-(D-q)/(v2*np.hypot(D-q, h2))
q_same = D*h1/(h1+h2)         # 直线与界面的交点
q_best = brentq(dF, 0, D)
alpha = math.atan2(q_best, h1)
beta = math.atan2(D-q_best, h2)
table([dict(位置='同速直线交点',q_m=q_same,当前用时_s=F(q_same)),
       dict(位置='当前最优交点',q_m=q_best,当前用时_s=F(q_best))])
table([dict(上层_sin角除速度=math.sin(alpha)/v1,
            下层_sin角除速度=math.sin(beta)/v2)])
q = np.linspace(0, D, 301)
fig, ax = plt.subplots()
ax.plot(q, F(q), color=BLUE)
ax.scatter([q_same, q_best], [F(q_same), F(q_best)], color=[ORANGE, GREEN])
ax.set(xlabel='过界点 q / m', ylabel='整条折线路线的时间 F(q) / s')
plt.show()
