for pid in ['6-1-C1', '6-1-C2']:
    saved = results.get(pid)
    if saved is None:
        print(pid, '未作答')
    elif saved[0] != ('a', float(a)):
        print(pid, '参数已变，请重算并重新作答')
    else:
        print(pid, saved[1])
print('预测与解释请按题旁参考自行核对。')
