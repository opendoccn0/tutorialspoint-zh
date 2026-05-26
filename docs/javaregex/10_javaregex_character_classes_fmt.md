# Java Regex - 匹配字符类

***

下面是在java中使用正则表达式匹配字符类的各种示例。

| 先生编号 | 构建与匹配 |
| --- | --- |
| 1 | [[ABC]](`/javaregex/javaregex_character_class_simple.htm`)a、b 或 c（简单类）。 |
| 2 | [[^abc]](`/javaregex/javaregex_character_class_negation.htm`)除 a、b 或 c（否定）之外的任何字符。 |
| 3 | [[a-zA-Z]](`/javaregex/javaregex_character_class_range.htm`)a 到 z 或 A 到 Z，包括边界值（范围）。 |
| 4 | [[广告[mp]]](`/javaregex/javaregex_character_class_union.htm`)a 到 d，或 m 到 p：[a-dm-p]（并集）。 |
| 5 | [[az&&[def]]](`/javaregex/javaregex_character_class_intersection.htm`)d、e 或 f（交集）。 |
| 6 | [[az&&[^bc]]](`/javaregex/javaregex_character_class_subtraction.htm`)a 到 z，b 和 c 除外：[ad-z]（减法） |
| 7 | [[az&&[^mp]]](`/javaregex/javaregex_character_class_subtraction1.htm`)a 到 z，而不是 m 到 p：[a-lq-z]（减法）。 |