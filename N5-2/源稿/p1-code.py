lam, delta, T_ode, n = 1.0, 0.1, 2.0, 40
assert lam in (-1.0, 0.0, 1.0) and -.2 <= delta <= .2 and .5 <= T_ode <= 3 and 20 <= n <= 400
dt = T_ode/n
times = np.linspace(0, T_ode, n+1)
states = [1.0]
for _ in range(n):
    states.append(states[-1]+dt*(lam*states[-1]+delta))
exact_biased = np.exp(lam*times) + (delta*times if lam == 0 else delta*np.expm1(lam*times)/lam)
exact_clean = np.exp(lam*times)
fig, ax = plt.subplots(figsize=(7, 3))
ax.plot(times, exact_clean, label="无偏精确解")
ax.plot(times, exact_biased, "--", label="有偏精确解")
ax.plot(times, states, ":", label="有偏欧拉解")
ax.set(xlabel="t", ylabel="状态 z"); ax.legend(); plt.show()
table(["段数", "欧拉法偏差（相对有偏精确解）", "变化率偏差造成的状态差"],
      [[n, abs(states[-1]-exact_biased[-1]), exact_biased[-1]-exact_clean[-1]]])
