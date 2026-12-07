x0, y0 = 1, 5
answer_C = None  # 填自己算出的常数
if not (-2<=x0<=2 and -10<=y0<=10): raise ValueError('指定点超出题旁范围')
status = check_C(answer_C,x0,y0)
checks['4-1-C1'] = ((x0,y0),status)
print('数据检查',status)
table(['试选C','在指定横坐标处的值','与指定纵坐标的差'],
      [[c,x0*x0+x0+c,x0*x0+x0+c-y0] for c in [-2,0,2]])
