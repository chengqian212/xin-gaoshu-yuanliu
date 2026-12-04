# E08。kind取'affine'、'square'或'constant'；a,b,x0取 -3 到3。
kind, a, b, x0 = 'affine', 2.0, 1.0, 1.0
answer = None
g, gp = {'affine': (lambda x: a*x+b, a),
         'square': (lambda x: x*x, 2*x0),
         'constant': (lambda x: b, 0.0)}[kind]
u0 = g(x0)
whole = lambda x: g(x)**3
table(['h', '完整中心差商', '两层相乘', '只算外层'],
      [(h, (whole(x0+h)-whole(x0-h))/(2*h), 3*u0*u0*gp, 3*u0*u0)
       for h in [.1, .01, .001]])
check('2-2-C2', answer, 3*u0*u0*gp, (kind, a, b, x0))
