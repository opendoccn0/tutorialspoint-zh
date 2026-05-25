# C++ 库 - <语言环境>

## 介绍
它是一个本地化库和一组特定于文化的功能，可以让程序在国际上更加可移植。

## 宣言
以下是 `std::locale` 的声明。

```
class locale;
```

### C++11
```
class locale;
```

### 功能
| 先生。 | 功能说明 |
| --- | --- |
| 1 | [`use_facet`](/cpp_standard_library/cpp_use_facet.htm)它用于访问语言环境的方面。 |
| 2 | [`has_facet`](/cpp_standard_library/cpp_has_facet.htm)它用于检查区域设置是否有方面。 |

### 便捷的界面
| 先生。 | 接口及说明 |
| --- | --- |
| 1 | [`isspace`](/cpp_standard_library/cpp_isspace.htm)它检查字符是否为空格。 |
| 2 | [`isprint`](/cpp_standard_library/cpp_isprint.htm)它检查字符是否可打印。 |
| 3 | [`iscntrl`](/cpp_standard_library/cpp_iscntrl.htm)它检查字符是否是控制字符。 |
| 4 | [`isupper`](/cpp_standard_library/cpp_isupper.htm)它检查字符是否为大写字母。 |
| 5 | [`islower`](/cpp_standard_library/cpp_islower.htm)它检查字符是否为小写字母。 |
| 6 | [`isalpha`](/cpp_standard_library/cpp_isalpha.htm)它检查字符是否是字母。 |
| 7 | [`isdigit`](/cpp_standard_library/cpp_isdigit.htm)它检查字符是否是十进制数字。 |
| 8 | [`ispunct`](/cpp_standard_library/cpp_ispunct.htm)它检查字符是否是标点符号。 |
| 9 | [`isxdigit`](/cpp_standard_library/cpp_isxdigit.htm)它检查字符是否是十六进制数字。 |
| 10 | [`isalnum`](/cpp_standard_library/cpp_isalnum.htm)它检查字符是否是字母数字。 |
| 11 | [`isgraph`](/cpp_standard_library/cpp_isgraph.htm)它检查字符是否具有图形表示。 |
| 12 | [`isblank`](/cpp_standard_library/cpp_isblank.htm)它检查字符是否为空白。 |

### 标准刻面
| 先生。 | 标准方面和描述 |
| --- | --- |
| 1 | [`ctype`](/cpp_standard_library/cpp_locale_ctype.htm)它是一个字符类型方面。 |
| 2 | [`ctype_byname`](/cpp_standard_library/cpp_locale_ctype_byname.htm)它是一个字符类型方面。 |
| 3 | [`codecvt`](/cpp_standard_library/cpp_locale_codecvt.htm)它用于转换代码集方面。 |
| 4 | [`codecvt_byname`](/cpp_standard_library/cpp_locale_codecvt_byname.htm)它用于转换代码集方面。 |
| 5 | [`num_get`](/cpp_standard_library/cpp_locale_num_get.htm)它是解析数值的一个方面。 |
| 6 | [`num_put`](/cpp_standard_library/cpp_locale_num_put.htm)它是格式化数值的一个方面。 |
| 7 | [`numpunct`](/cpp_standard_library/cpp_locale_numpunct.htm)它是一个数字标点符号方面。 |
| 8 | [`numpunct_byname`](/cpp_standard_library/cpp_locale_numpunct_byname.htm)它是一个数字标点符号方面。 |
| 9 | [`collate`](/cpp_standard_library/cpp_locale_collate.htm)它是比较和散列字符串的一个方面。 |
| 10 | [`collate_byname`](/cpp_standard_library/cpp_locale_collate_byname.htm)它是比较和散列字符串的一个方面。 |
| 11 | [`time_get`](/cpp_standard_library/cpp_locale_time_get.htm)它是解析日期和时间的一个方面。 |
| 12 | [`time_get_byname`](/cpp_standard_library/cpp_locale_time_get_byname.htm)它是解析日期和时间的一个方面。 |
| 13 | [`time_put`](/cpp_standard_library/cpp_locale_time_put.htm)它是格式化日期和时间的一个方面。 |
| 14 | [`time_put_byname`](/cpp_standard_library/cpp_locale_time_put_byname.htm)它是格式化日期和时间的一个方面。 |
| 15 | [`money_get`](/cpp_standard_library/cpp_locale_money_get.htm)这是解析货币表达式的一个方面。 |
| 16 | [`money_put`](/cpp_standard_library/cpp_locale_money_put.htm)它是格式化货币表达式的一个方面。 |
| 17 | [`moneypunct`](/cpp_standard_library/cpp_locale_moneypunct.htm)这是货币标点符号方面。 |
| 18 | [`moneypunct_byname`](/cpp_standard_library/cpp_locale_moneypunct_byname.htm)这是货币标点符号方面。 |
| 19 | [`messages`](/cpp_standard_library/cpp_locale_messages.htm)它是访问消息目录的一个方面。 |
| 20 | [`messages_byname`](/cpp_standard_library/cpp_locale_messages_byname.htm)它是访问消息目录的一个方面。 |

### 班级
| 先生。 | 类别及描述 |
| --- | --- |
| 1 | [`locale`](/cpp_standard_library/cpp_locale_locale.htm)它是一个区域设置类。 |