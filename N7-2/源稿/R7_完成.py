active = {"7-2-C1": (globals().get("H"),), "7-2-C2": (globals().get("c"),)}
passed = 0
for qid, signature in active.items():
    item = progress.get(qid)
    if item is None:
        text = "未作答"
    elif item["signature"] != signature:
        text = "参数已改变，须重新运行对应题并作答"
    else:
        text = {"passed": "已通过", "unanswered": "未作答", "rejected": "尚未通过",
                "invalid": "答案类型无效", "stale": "参数已改变，先清回答案"}.get(item["state"], "未作答")
        passed += item["state"] == "passed"
    print(qid, text)
print(f"自动数值核对：{passed}/2已通过。E1、E2、P1请按折叠解释自查。")
