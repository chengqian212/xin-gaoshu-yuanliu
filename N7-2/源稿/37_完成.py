core_ids = ['7-2-C1', '7-2-C3', '7-2-C4']
rows = [dict(题号=p,状态=checks.get(p,{}).get('state','未作答')) for p in core_ids]
table(rows)
passed = sum(r['状态']=='已通过' for r in rows)
unanswered = sum(r['状态']=='未作答' for r in rows)
print(f'核心数据检查已通过 {passed}/3，未作答 {unanswered}/3。')
