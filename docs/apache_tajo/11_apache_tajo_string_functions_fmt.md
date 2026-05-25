# Apache Tajo - 字符串函数

---

下表列出了 Tajo 中的字符串函数。

| 编号 | 功能说明 |
| --- | --- |
| 1 | [`concat(字符串1, ..., 字符串N)`](/apache_tajo/apache_tajo_concat.htm)连接给定的字符串。 |
| 2 | [`length(字符串)`](/apache_tajo/apache_tajo_length_string.htm)返回给定字符串的长度。 |
| 3 | [`lower(字符串)`](/apache_tajo/apache_tajo_lower_string.htm)返回字符串的小写格式。 |
| 4 | [`upper(字符串)`](/apache_tajo/apache_tajo_upper_string.htm)返回给定字符串的大写格式。 |
| 5 | [`ascii(字符串文本)`](/apache_tajo/apache_tajo_ascii_char.htm)返回文本第一个字符的 ASCII 代码。 |
| 6 | [`bit_length(字符串文本)`](/apache_tajo/apache_tajo_bit_length.htm)返回字符串中的位数。 |
| 7 | [`char_length(字符串文本)`](/apache_tajo/apache_tajo_char_length.htm)返回字符串中的字符数。 |
| 8 | [`octet_length(字符串文本)`](/apache_tajo/apache_tajo_octet_length.htm)返回字符串中的字节数。 |
| 9 | [`digest(输入文本, 方法文本)`](/apache_tajo/apache_tajo_digest.htm)计算字符串的`摘要`哈希。这里，第二个参数`方法`指的是哈希方法。 |
| 10 | [`initcap(字符串文本)`](/apache_tajo/apache_tajo_initcap.htm)将每个单词的第一个字母转换为大写。 |
| 11 | [`md5(字符串文本)`](/apache_tajo/apache_tajo_md5.htm)计算字符串的`MD5`哈希值。 |
| 12 | [`left(字符串文本, 整数大小)`](/apache_tajo/apache_tajo_left.htm)返回字符串中的前 n 个字符。 |
| 13 | [`right(字符串文本, 整数大小)`](/apache_tajo/apache_tajo_right.htm)返回字符串中的最后 n 个字符。 |
| 14 | [`locate(源文本, 目标文本, 起始索引)`](/apache_tajo/apache_tajo_locate.htm)返回指定子字符串的位置。 |
| 15 | [`strposb(源文本, 目标文本)`](/apache_tajo/apache_tajo_strposb.htm)返回指定子字符串的二进制位置。 |
| 16 | [`substr(源文本, 起始索引, 长度)`](/apache_tajo/apache_tajo_substr.htm)返回指定长度的子字符串。 |
| 17 | [`trim(字符串文本[, 字符文本])`](/apache_tajo/apache_tajo_trim.htm)删除字符串开头/结尾/两端的字符（默认为空格）。 |
| 18 | [`split_part(字符串文本, 分隔符文本, 字段 int)`](/apache_tajo/apache_tajo_split_part.htm)按分隔符拆分字符串并返回给定字段（从 1 开始计数）。 |
| 19 | [`regexp_replace(字符串文本, 模式文本, 替换文本)`](/apache_tajo/apache_tajo_regexp_replace.htm)替换与给定正则表达式模式匹配的子字符串。 |
| 20 | [`reverse(字符串)`](/apache_tajo/apache_tajo_reverse.htm)对字符串执行反向操作。 |