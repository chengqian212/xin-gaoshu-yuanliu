mu, H, g = .2, 1., 9.8
curvature, arc_mu, samples = .35, .2, 200
if mu<0 or H<=0 or not 0<=curvature<=.6 or not 0<=arc_mu<=.4 or samples<20:
    raise ValueError("μ非负，H为正，0≤curvature≤0.6，0≤arc_mu≤0.4，samples≥20。")
rows=[]
for degrees in [30,45,60]:
    angle=math.radians(degrees)
    threshold={30:1/math.sqrt(3),45:1.,60:math.sqrt(3)}[degrees]
    acceleration=g*math.cos(angle)*(threshold-mu)
    can_start=mu<threshold
    time=math.sqrt(2*(H/math.sin(angle))/acceleration) if can_start else math.inf
    rows.append(dict(斜面角_deg=degrees,能从静止起动=can_start,用时_s=time))
table(rows)
s=np.linspace(0,1,samples+1)
zeta=math.pi/3-curvature*s
forcing=2*g*(np.sin(zeta)-arc_mu*np.cos(zeta))
factor=np.exp(2*arc_mu*curvature*s)
w_with=cumulative_trapezoid(factor*forcing,s,initial=0)/factor
w_without=cumulative_trapezoid(forcing,s,initial=0)
fig,axes=plt.subplots(1,
    2,
    figsize=(10,
        3.3))
axes[0].plot(s,
    w_with,
    label="保留曲率损失",
    color=BLUE)
axes[0].plot(s,
    w_without,
    "--",
    label="删去该项",
    color=ORANGE)
axes[0].set(xlabel="弧长 s / m",
    ylabel="速度平方 w / (m²/s²)")
axes[0].legend()
axes[1].plot(s,w_without-w_with,color=GREEN)
axes[1].set(xlabel="弧长 s / m",ylabel="两种写法的 w 差 / (m²/s²)")
plt.show()
