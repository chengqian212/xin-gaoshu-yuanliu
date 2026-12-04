current={'2-4-C1':(a,h),'2-4-C2':(radius,eps)}
rows=[]
for key,params in current.items():
    state,old=checks.get(key,('未作答',params))
    rows.append((key,state if old==params else '参数已变，请重新作答'))
table(['核心数据题','当前状态'],rows)
