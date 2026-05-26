# 所有格量词的例子

***

所有格量词与贪婪量词类似。它通过检查整个字符串来指示引擎启动。如果它不起作用，如果匹配失败并且没有回溯，则在某种意义上是不同的。以下是在 java 中使用正则表达式的所有格量词的各种示例。

| 先生编号 | 构建与匹配 |
| --- | --- |
| 1 | [`X?+`](/javaregex/javaregex_possesive_once.htm)`X`，一次或根本不。 |
| 2 | [`X*+`](/javaregex/javaregex_possesive_zero.htm)`X`，零次或多次 |
| 3 | [`X++`](/javaregex/javaregex_possesive_one.htm)`X`，一次或多次。 |
| 4 | [`X{n}+`](/javaregex/javaregex_possesive_exact_n.htm)`X`，正好n次。 |
| 5 | [`X{n,}+`](/javaregex/javaregex_possesive_atleast_n.htm)`X`，至少n次。 |
| 6 | [`X{n,m}+`](/javaregex/javaregex_possesive_atleast_nm.htm)`X`，至少n次但不超过m次 |