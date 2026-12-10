# 第 4 天复盘（12 月 10 日）

1. 今天做了什么：
   - 自己接 GET /conversations 接口，limit=5 返回 5 条
   - 给 get_recent_conversations 补 try/finally
   - 自己写 export_conversations(path)，导出 JSON 并读回 13 条
   - 自己写 @dataclass Conversation 类，把 JSON 的 dict 转成对象列表打印

2. Python 最生疏的地方：
    with open()这一函数
    json.dump  json.load是干啥
    装饰器
   （你填，比如：库函数干啥、有什么参数不明白；类定义和函数调用的写法分不清）

3. 今天新理解的概念：
    装饰器干嘛 
    dict和dataclass的区别
   （你填，比如：dict 和 dataclass 的区别，装饰器自动生成 __init__）

4. 卡最久的问题和怎么解决的：
    from db.py import写错 解决：模块不需要加上.py
    返回都是要加上return
    append后面要有括号
   （你填，参考：from db.py import 写错；接口漏 return；append 漏括号没报错也没输出）

5. 明天要解决的问题（我填）：
   进第 5 天，按第 1 周路线往下走，具体任务看明天简报。

anti-vision（一句，你自己写）：
   不想变成只能在家靠着父母的一个人
   （你最不想让自己变成什么样，写一句就行）