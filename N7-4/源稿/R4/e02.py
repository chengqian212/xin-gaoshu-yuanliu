# N02第一段：先只计算前1年。
h=.01
t,z=euler(T=1,h=h)
table(np.column_stack([t[:6],z[:6]*100]),['时间（年）','兔子（只）','狐狸（只）'])
timeplot(t,z,'前1年的数量记录')
