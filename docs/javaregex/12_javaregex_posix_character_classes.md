# 匹配 POSIX 字符类

* * *

以下是在 java 中使用正则表达式匹配 POSIX 字符类的各种示例。

| 先生编号 | 构建与匹配 |
| 1 | [\p{降低}](/javaregex/javaregex_posix_class_lower.htm)小写字母字符：[az]。 |
| 2 | [\p{上}](/javaregex/javaregex_posix_class_upper.htm)大写字母字符：[AZ]。 |
| 3 | [\p{ASCII}](/javaregex/javaregex_posix_class_ascii.htm)所有 ASCII：[\x00-\x7F]。 |
| 4 | [\p{阿尔法}](/javaregex/javaregex_posix_class_alpha.htm)字母字符：[\p{Lower}\p{Upper}]。 |
| 5 | [\p{数字}](/javaregex/javaregex_posix_class_digit.htm)十进制数字：[0-9]。 |
| 6 | [\p{Alnum}](/javaregex/javaregex_posix_class_alnum.htm)字母数字字符：[\p{Alpha}\p{Digit}]。 |
| 7 | [\p{标点}](/javaregex/javaregex_posix_class_punct.htm)标点符号：!"#$%&'()*+,-./:;<=>?@[\]^_>{&#124;}< 之一。 |
| 8 | [\p{图}](/javaregex/javaregex_posix_class_graph.htm)可见字符：[\p{Alnum}\p{Punct}]。 |
| 9 | [\p{打印}](/javaregex/javaregex_posix_class_print.htm)可打印字符：[\p{Graph}\x20]。 |
| 10 | [\p{空白}](/javaregex/javaregex_posix_class_blank.htm)空格或制表符：[ \t]。 |
| 11 | [\p{X数字}](/javaregex/javaregex_posix_class_xdigit.htm)十六进制数字：[0-9a-fA-F]。 |
| 12 | [\p{空格}](/javaregex/javaregex_posix_class_space.htm)空白字符：[ \t\n\x0B\f\r]。 |