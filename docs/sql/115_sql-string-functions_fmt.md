# SQL - 字符串函数

SQL 字符串函数主要用于字符串操作。下表详细介绍了重要的字符串函数 -

| 序号 | 功能说明 |
| --- | --- |
| 1 | [`ASCII()`](/sql/sql-string-functions-ascii.htm) 返回最左边字符的数值 |
| 2 | [`CHAR()`](/sql/sql-string-functions-char.htm) 返回每个传递的整数的字符 |
| 3 | [`CHARINDEX()`](/sql/sql-string-functions-charindex.htm) 返回给定字符串中子字符串的位置。 |
| 4 | [`CONCAT_WS()`](/sql/sql-string-functions-concat-ws.htm) 返回带有分隔符的连接 |
| 5 | [`CONCAT()`](/sql/sql-string-functions-concat.htm) 返回连接的字符串 |
| 6 | [`DIFFERENCE()`](/sql/sql-string-functions-difference.htm) 返回一个整数值，测量两个不同表达式（字符串）的 `SOUNDEX()` 值之间的差异。 |
| 7 | [`ESCAPE()`](/sql/sql-string-functions-escape.htm) 返回带有转义字符的文本。 |
| 8 | [`FORMAT()`](/sql/sql-string-functions-format.htm) 返回格式化的字符串。 |
| 9 | [`LEFT()`](/sql/sql-string-functions-left.htm) 返回提取的字符串。 |
| 10 | [`LEN()`](/sql/sql-string-functions-len.htm) 返回给定字符串的长度。 |
| 11 | [`LOWER()`](/sql/sql-string-functions-lower.htm) 返回给定字符串的小写形式。 |
| 12 | [`LTRIM()`](/sql/sql-string-functions-ltrim.htm) 从左侧找到的字符串中删除所有空格和字符后返回一个字符串。 |
| 13 | [`NCHAR()`](/sql/sql-string-functions-nchar.htm) 根据数字代码返回 Unicode 字符。 |
| 14 | [`PATINDEX()`](/sql/sql-string-functions-patindex.htm) 返回模式在字符串中的位置。 |
| 15 | [`QUOTENAME()`](/sql/sql-string-functions-quotename.htm) 返回带有分隔符的字符串 |
| 16 | [`REPLACE()`](/sql/sql-string-functions-replace.htm) 通过用指定字符串替换所有出现的字符串特定部分（子字符串）来返回新字符串。 |
| 17 | [`REPLICATE()`](/sql/sql-string-functions-replicate.htm) 返回重复值。 |
| 18 | [`REVERSE()`](/sql/sql-string-functions-reverse.htm) 返回一个反转的字符串。 |
| 19 | [`RIGHT()`](/sql/sql-string-functions-right.htm) 返回实际（当前）字符串中最右边的字符。 |
| 20 | [`RTRIM()`](/sql/sql-string-functions-rtrim.htm) 删除所有尾随空格后返回一个字符串。 |
| 21 | [`SOUNDEX()`](/sql/sql-string-functions-soundex.htm) 返回 `Soundex` 字符串。 |
| 22 | [`SPACE()`](/sql/sql-string-functions-space.htm) 返回由 N 个空格字符组成的字符串。 |
| 23 | [`STR()`](/sql/sql-string-functions-str.htm) 以字符串形式返回数字。 |
| 24 | [`STRING_AGG()`](/sql/sql-string-functions-string-agg.htm) 连接字符串表达式的值并在它们之间放置分隔符值。 |
| 25 | [`STRING_SPLIT()`](/sql/sql-string-functions-string-split.htm) 将字符串拆分为子字符串行。 |
| 26 | [`STUFF()`](/sql/sql-string-functions-stuff.htm) 通过在指定的删除位置插入第二个表达式来返回一个新字符串。 |
| 27 | [`SUBSTRING()`](/sql/sql-string-functions-substring.htm) 返回字符的部分。 |
| 28 | [`TRANSLATE()`](/sql/sql-string-functions-translate.htm) 从第一个参数返回一个字符串。 |
| 29 | [`TRIM()`](/sql/sql-string-functions-trim.htm) 返回修剪后的字符串。 |
| 30 | [`UNICODE()`](/sql/sql-string-functions-unicode.htm) 返回第一个字符的整数值。 |
| 31 | [`UPPER()`](/sql/sql-string-functions-upper.htm) 返回所有字符均为大写的字符串。 |