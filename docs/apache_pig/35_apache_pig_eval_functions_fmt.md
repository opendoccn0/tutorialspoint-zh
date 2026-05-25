# Apache Pig - 评估函数

Apache Pig 提供各种内置函数，即`eval`、`load`、`store`、`math`、`string`、`bag`和`tuple`函数。

## 评估函数

下面给出的是Apache Pig 提供的`eval`函数列表。

| 序列号 | 功能说明 |
| --- | --- |
| 1 | [`平均值()`](/apache_pig/apache_pig_avg.htm)计算袋子内数值的平均值。 |
| 2 | [`袋到字符串()`](/apache_pig/apache_pig_bagtostring.htm)将包的元素连接成字符串。连接时，我们可以在这些值之间放置分隔符（可选）。 |
| 3 | [`连接()`](/apache_pig/apache_pig_concat.htm)连接两个或多个相同类型的表达式。 |
| 4 | [`数数（）`](/apache_pig/apache_pig_count.htm)获取包中元素的数量，同时计算包中元组的数量。 |
| 5 | [`COUNT_STAR()`](/apache_pig/apache_pig_count_star.htm)它类似于`COUNT()`函数。它用于获取包中元素的数量。 |
| 6 | [`差异()`](/apache_pig/apache_pig_diff.htm)比较元组中的两个包（字段）。 |
| 7 | [`是空的（）`](/apache_pig/apache_pig_isempty.htm)检查袋子或地图是否是空的。 |
| 8 | [`最大限度（）`](/apache_pig/apache_pig_max.htm)计算单列包中的列（数值或字符数组）的最高值。 |
| 9 | [`最小值()`](/apache_pig/apache_pig_min.htm)获取单列包中某一列的最小值（数值或字符数组）。 |
| 10 | [`拔取元组()`](/apache_pig/apache_pig_plucktuple.htm)使用 Pig Latin `PluckTuple()`函数，我们可以定义一个字符串 Prefix 并过滤关系中以给定前缀开头的列。 |
| 11 | [`尺寸（）`](/apache_pig/apache_pig_size.htm)基于任何 Pig 数据类型计算元素数量。 |
| 12 | [`减去（）`](/apache_pig/apache_pig_subtract.htm)减去两个袋子。它接受两个包作为输入并返回一个包，其中包含第一个包中不在第二个包中的元组。 |
| 13 | [`和（）`](/apache_pig/apache_pig_sum.htm)获取单列包中某一列的数值总和。 |
| 14 | [`代币化()`](/apache_pig/apache_pig_tokenize.htm)将字符串（包含一组单词）拆分为单个元组并返回一个包含拆分操作输出的包。 |