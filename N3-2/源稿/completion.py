table(['数值题','状态'],[(qid,checks.get(qid,'未作答')) for qid in ['3-2-C1','3-2-C2']])
print('通过项数',sum(s=='通过' for s in checks.values()),'/ 2')
