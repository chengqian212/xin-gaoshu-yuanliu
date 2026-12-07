base = 6
integer(base, 3, 24)
table(['边数 n', '内接面积 A', '外切面积 U', 'U-A'],
      [(n,n/2*np.sin(2*np.pi/n),n*np.tan(np.pi/n),
        n*np.tan(np.pi/n)-n/2*np.sin(2*np.pi/n)) for n in [base*2**j for j in range(4)]])
