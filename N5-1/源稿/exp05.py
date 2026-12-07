shift = 1.0
if isinstance(shift, bool) or not isinstance(shift, Real) or not math.isfinite(shift) or not -2 <= shift <= 2:
    raise ValueError('shift 请填写-2到2之间的实数。')
table(['高度 y', '左端点', '右端点', '截线长'],
      [(float(y),float(shift*y),float(2+shift*y),float((2+shift*y)-shift*y)) for y in np.linspace(0,1,6)])
