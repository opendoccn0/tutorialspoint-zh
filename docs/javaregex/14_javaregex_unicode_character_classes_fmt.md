# 匹配 Unicode 字符类

***

以下是在 java 中使用正则表达式匹配 Unicode 字符类的各种示例。

| 先生编号 | 构建与匹配 |
| --- | --- |
| 1 | `[\p{是拉丁语}](/javaregex/javaregex_unicode_class_latin.htm)`拉丁文字字符。 |
| 2 | `[\p{希腊语}](/javaregex/javaregex_unicode_class_greek.htm)`希腊方块中的一个角色。 |
| 3 | `[\p{卢}](/javaregex/javaregex_unicode_class_category.htm)`一个大写字母。 |
| 4 | `[\p{按字母顺序}](/javaregex/javaregex_unicode_class_alphabetic.htm)`字母字符（二进制属性）。 |
| 5 | `[\p{Sc}](/javaregex/javaregex_unicode_class_currency.htm)`货币符号。 |
| 6 | `[\P{希腊语}](/javaregex/javaregex_unicode_class_negation.htm)`除希腊语块中的一个字符外的任何字符。 |
| 7 | `[[\p{L}&&[^\p{Lu}]]](/javaregex/javaregex_unicode_class_substraction.htm)`除大写字母外的任何字母。 |