for key in ['2-3-C1','2-3-C2']:
    print(key,checks.get(key,{'状态':'尚未运行'}))
print('已通过',sum(c['状态']=='已通过' for c in checks.values()),'/ 2；思维实验和解释另行自查。')
