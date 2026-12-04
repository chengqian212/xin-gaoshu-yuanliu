entry=checks.get('3-1-C1')
if entry is None:
    print('C1尚未运行。')
elif entry['parameters']!=repr((tol,answer_x)):
    print('C1参数或答案已改变，请重跑第五部分实验。')
else:
    print('C1数据状态',{'unanswered':'未填写','passed':'已通过','rejected':'待修改','error':'输入需修改'}[entry['state']])
print('思维实验、预测和解释不计入自动分数，请用折叠解释自查。')
