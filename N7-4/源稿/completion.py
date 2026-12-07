display(table([RESULTS.get(pid,{"题号":pid,"状态":"尚未运行","当前参数":""})
               for pid in CORE_IDS],columns=["题号","状态","当前参数"]))
print("数字核对后，请回看各部分的解释；开放任务不计入自动通过数量。")
