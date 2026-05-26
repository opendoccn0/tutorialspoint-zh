# NumPy - 字符串函数

## 函数列表

以下函数用于对数据类型 `numpy.string_` 或 `numpy.unicode_` 的数组执行向量化字符串操作。它们基于 Python 内置库中的标准字符串函数。

| 序号 | 功能说明 |
| :--- | :--- |
| 1 | [`add()`](/numpy/numpy_char_add.htm) 返回两个 `str` 或 `Unicode` 数组的按元素字符串连接 |
| 2 | [`multiply()`](/numpy/numpy_char_multiply.htm) 返回具有多个元素连接的字符串 |
| 3 | [`center()`](/numpy/numpy_char_center.htm) 返回给定字符串的副本，其中元素以指定长度的字符串为中心 |
| 4 | [`capitalize()`](/numpy/numpy_char_capitalize.htm) 返回仅第一个字符大写的字符串的副本 |
| 5 | [`title()`](/numpy/numpy_char_title.htm) 返回字符串或 `unicode` 的按元素标题大小写版本 |
| 6 | [`lower()`](/numpy/numpy_char_lower.htm) 返回一个数组，其中元素转换为小写 |
| 7 | [`upper()`](/numpy/numpy_char_upper.htm) 返回一个数组，其中元素转换为大写 |
| 8 | [`split()`](/numpy/numpy_char_string_split.htm) 使用分隔符分隔符返回字符串中单词的列表 |
| 9 | [`splitlines()`](/numpy/numpy_char_splitlines.htm) 返回元素中的行列表，在行边界处断开 |
| 10 | [`strip()`](/numpy/numpy_char_strip.htm) 返回删除了前导和尾随字符的副本 |
| 11 | [`join()`](/numpy/numpy_char_join.htm) 返回一个字符串，它是序列中字符串的串联 |
| 12 | [`replace()`](/numpy/numpy_char_replace.htm) 返回字符串的副本，其中所有出现的子字符串都被新字符串替换 |
| 13 | [`decode()`](/numpy/numpy_char_decode.htm) 按元素调用 `str.decode` |
| 14 | [`encode()`](/numpy/numpy_char_encode.htm) 按元素调用 `str.encode` |

## 说明

这些函数在字符数组类 (`numpy.char`) 中定义。旧的 Numarray 包包含 `chararray` 类。`numpy.char` 类中的上述函数在执行向量化字符串操作时非常有用。