# E04。研究u=2+ax、v=1+bx在x=0处；a,b取 -3 到3。
a, b = 1.0, 2.0
answer = None
hs = [.1, .01, -.01, -.1]
table(['h', '角块面积', '角块/h', '完整面积差商'],
      [(h, a*b*h*h, a*b*h, a+2*b+a*b*h) for h in hs])
check('2-2-C1', answer, a+2*b, (a, b))
