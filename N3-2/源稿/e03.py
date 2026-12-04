h0 = 0.01
answer_c2 = None
assert 0.001 <= h0 <= 0.05
xs = 1+h0*np.array([-1,-0.1,0.1,1])
table(['x','原商约分后','第一轮导数商','第二轮导数商','再求一次'],
      [(x,(x+2)/(x+1),(3*x+3)/(3*x+1),6*x/(6*x-2),1) for x in xs])
check('3-2-C2',answer_c2,3/2)
