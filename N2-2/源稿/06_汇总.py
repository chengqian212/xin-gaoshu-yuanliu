# 完成情况不计入代码实验。
for qid in ['2-2-C1', '2-2-C2', '2-2-C3']:
    status, parameters = checks.get(qid, ('尚未运行', ()))
    print(qid, status, '所答参数', parameters)
print('数值已通过', sum(s == '已通过' for s, p in checks.values()), '/ 3')
print('思维实验、预测理由与前沿探索按折叠依据自查。')
