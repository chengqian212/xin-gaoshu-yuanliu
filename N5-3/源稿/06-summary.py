state,old_tol=checks.get('5-3-C1',('未作答',None))
if old_tol!=tol:state='参数已改变，原结果失效，请重新作答'
table(['题号','数据检查'],[['5-3-C1',state]])
print('思维实验与文字解释按正文自查，不计入自动通过数。')
