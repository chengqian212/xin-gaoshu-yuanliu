current_status = check_C(answer_C,x0,y0)
if checks.get('4-1-C1',(None,''))[0] != (x0,y0):
    current_status = '指定点已变，请重新运行C1'
table(['数据任务','状态'],[['4-1-C1',current_status]])
