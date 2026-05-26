# 不情愿的量词的例子

不情愿的量词指示搜索引擎从字符串中尽可能短的部分开始。一旦找到匹配，引擎继续；否则，它会向正在检查的字符串部分添加一个字符并进行搜索，依此类推。此过程一直持续到找到匹配项或整个字符串已用完为止。以下是在`java`中使用正则表达式的`Reluctant`量词的各种示例。

| 先生编号 | 构建与匹配 |
| --- | --- |
| 1 | [`X？？`](/javaregex/javaregex_reluctant_once.htm)`X`，一次或根本不。 |
| 2 | [`X*？`](/javaregex/javaregex_reluctant_zero.htm)`X`，零次或多次 |
| 3 | [`X+？`](/javaregex/javaregex_reluctant_one.htm)`X`，一次或多次。 |
| 4 | [`X{n}？`](/javaregex/javaregex_reluctant_exact_n.htm)`X`，正好n次。 |
| 5 | [`X{n,}?`](/javaregex/javaregex_reluctant_atleast_n.htm)`X`，至少n次。 |
| 6 | [`X{n,m}?`](/javaregex/javaregex_reluctant_atleast_nm.htm)`X`，至少n次但不超过m次 |