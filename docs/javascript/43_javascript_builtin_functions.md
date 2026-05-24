# JavaScript 内置函数

* * *

## 数字方法

Number 对象仅包含默认方法，这些方法是每个对象定义的一部分。

| 先生。 | 方法及说明 |
| 1 | [构造函数（）](/javascript/number_constructor.htm)返回创建该对象实例的函数。默认情况下，这是 Number 对象。 |
| 2 | [toExponential()](/javascript/number_toexponential.htm)强制数字以指数表示法显示，即使该数字位于 JavaScript 通常使用标准表示法的范围内。 |
| 3 | [固定()](/javascript/number_tofixed.htm)设置小数点右侧特定位数的数字格式。 |
| 4 | [toLocaleString()](/javascript/number_tolocalestring.htm)返回当前数字的字符串值版本，其格式可能会根据浏览器的区域设置而有所不同。 |
| 5 | [toPrecision()](/javascript/number_toprecision.htm)定义要显示的数字总数（包括小数点左右的数字）。 |
| 6 | [toString()](/javascript/number_tostring.htm)返回数字值的字符串表示形式。 |
| 7 | [的价值（）](/javascript/number_valueof.htm)返回数字的值。 |

## 布尔方法

以下是每种方法及其描述的列表。

| 先生。 | 方法及说明 |
| 1 | [源（）](/javascript/boolean_tosource.htm)返回一个包含布尔对象来源的字符串；您可以使用此字符串创建等效的对象。 |
| 2 | [toString()](/javascript/boolean_tostring.htm)根据对象的值返回“true”或“false”字符串。 |
| 3 | [的价值（）](/javascript/boolean_valueof.htm)返回布尔对象的原始值。 |

## 字符串方法

以下是每种方法及其描述的列表。

| 先生。 | 方法及说明 |
| 1 | [charAt()](/javascript/string_charat.htm)返回指定索引处的字符。 |
| 2 | [字符代码At()](/javascript/string_charcodeat.htm)返回一个数字，指示给定索引处字符的 Unicode 值。 |
| 3 | [连接（）](/javascript/string_concat.htm)组合两个字符串的文本并返回一个新字符串。 |
| 4 | [指数（）](/javascript/string_indexof.htm)返回调用 String 对象中指定值第一次出现的索引，如果未找到则返回 -1。 |
| 5 | [最后索引()](/javascript/string_lastindexof.htm)返回调用 String 对象中最后一次出现的指定值的索引，如果未找到则返回 -1。 |
| 6 | [语言环境比较()](/javascript/string_localecompare.htm)返回一个数字，指示引用字符串在排序顺序中是位于给定字符串之前还是之后，或者是否与给定字符串相同。 |
| 7 | [长度（）](/javascript/string_length.htm)返回字符串的长度。 |
| 8 | [匹配（）](/javascript/string_match.htm)用于将正则表达式与字符串进行匹配。 |
| 9 | [代替（）](/javascript/string_replace.htm)用于查找正则表达式和字符串之间的匹配，并用新的子字符串替换匹配的子字符串。 |
| 10 | [搜索（）](/javascript/string_search.htm)执行正则表达式和指定字符串之间的匹配搜索。 |
| 11 | [片（）](/javascript/string_slice.htm)提取字符串的一部分并返回一个新字符串。 |
| 12 | [分裂（）](/javascript/string_split.htm)通过将字符串分成子字符串，将 String 对象拆分为字符串数组。 |
| 13 | [子字符串()](/javascript/string_substr.htm)返回字符串中从指定位置开始到指定字符数的字符。 |
| 14 | [子串()](/javascript/string_substring.htm)返回字符串中两个索引之间的字符。 |
| 15 | [toLocaleLowerCase()](/javascript/string_tolocalelowercase.htm)字符串中的字符将转换为小写，同时尊重当前区域设置。 |
| 16 | [toLocaleUpperCase()](/javascript/string_tolocaleuppercase.htm)字符串中的字符将转换为大写，同时考虑当前区域设置。 |
| 17 号 | [toLowerCase()](/javascript/string_tolowercase.htm)返回转换为小写的调用字符串值。 |
| 18 | [toString()](/javascript/string_tostring.htm)返回表示指定对象的字符串。 |
| 19 | [toUpperCase()](/javascript/string_touppercase.htm)返回转换为大写的调用字符串值。 |
| 20 | [的价值（）](/javascript/string_valueof.htm)返回指定对象的原始值。 |

## 字符串 HTML 包装器

以下是每个方法的列表，这些方法返回包装在适当 HTML 标记内的字符串的副本。

| 先生。 | 方法及说明 |
| 1 | [锚（）](/javascript/string_anchor.htm)创建用作超文本目标的 HTML 锚点。 |
| 2 | [大的（）](/javascript/string_big.htm)创建一个以大字体显示的字符串，就像在 <big> 标记中一样。 |
| 3 | [眨（）](/javascript/string_blink.htm)创建一个闪烁的字符串，就像在 <blink> 标记中一样。 |
| 4 | [大胆的（）](/javascript/string_bold.htm)创建一个以粗体显示的字符串，就像在 <b> 标记中一样。 |
| 5 | [固定的（）](/javascript/string_fixed.htm)使字符串以固定间距字体显示，就像在 <tt> 标记中一样 |
| 6 | [字体颜色（）](/javascript/string_fontcolor.htm)使字符串以指定颜色显示，就像在 <font color="color"> 标记中一样。 |
| 7 | [字体大小（）](/javascript/string_fontsize.htm)使字符串以指定的字体大小显示，就像在 <font size="size"> 标记中一样。 |
| 8 | [斜体()](/javascript/string_italics.htm)使字符串变为斜体，就像它位于 <i> 标记中一样。 |
| 9 | [关联（）](/javascript/string_link.htm)创建请求另一个 URL 的 HTML 超文本链接。 |
| 10 | [小的（）](/javascript/string_small.htm)使字符串以小字体显示，就像在 <small> 标记中一样。 |
| 11 | [罢工（）](/javascript/string_strike.htm)使字符串显示为删除线文本，就像它位于 <strike> 标记中一样。 |
| 12 | [子()](/javascript/string_sub.htm)使字符串显示为下标，就像在 <sub> 标记中一样 |
| 13 | [sup()](/javascript/string_sup.htm)使字符串显示为上标，就好像它位于 <sup> 标记中一样 |

## 数组方法

以下是每种方法及其描述的列表。

| 先生。 | 方法及说明 |
| 1 | [连接（）](/javascript/array_concat.htm)返回一个由该数组与其他数组和/或值连接组成的新数组。 |
| 2 | [每一个（）](/javascript/array_every.htm)如果此数组中的每个元素都满足提供的测试函数，则返回 true。 |
| 3 | [筛选（）](/javascript/array_filter.htm)创建一个新数组，其中包含该数组中所提供的过滤函数返回 true 的所有元素。 |
| 4 | [forEach()](/javascript/array_foreach.htm)为数组中的每个元素调用一个函数。 |
| 5 | [指数（）](/javascript/array_indexof.htm)返回数组中等于指定值的元素的第一个（最小）索引，如果未找到，则返回 -1。 |
| 6 | [加入（）](/javascript/array_join.htm)将数组的所有元素连接成一个字符串。 |
| 7 | [最后索引()](/javascript/array_lastindexof.htm)返回数组中等于指定值的元素的最后一个（最大）索引，如果未找到，则返回 -1。 |
| 8 | [地图（）](/javascript/array_map.htm)创建一个新数组，其中包含对该数组中每个元素调用提供的函数的结果。 |
| 9 | [流行音乐（）](/javascript/array_pop.htm)从数组中删除最后一个元素并返回该元素。 |
| 10 | [推（）](/javascript/array_push.htm)将一个或多个元素添加到数组末尾并返回数组的新长度。 |
| 11 | [减少（）](/javascript/array_reduce.htm)同时对数组的两个值（从左到右）应用函数，以将其减少为单个值。 |
| 12 | [减少右()](/javascript/array_reduceright.htm)同时对数组的两个值（从右到左）应用函数，以将其减少为单个值。 |
| 13 | [撤销（）](/javascript/array_reverse.htm)反转数组元素的顺序 - 第一个变为最后一个，最后一个变为第一个。 |
| 14 | [转移（）](/javascript/array_shift.htm)从数组中删除第一个元素并返回该元素。 |
| 15 | [片（）](/javascript/array_slice.htm)提取数组的一部分并返回一个新数组。 |
| 16 | [一些（）](/javascript/array_some.htm)如果此数组中至少有一个元素满足提供的测试函数，则返回 true。 |
| 17 号 | [源（）](/javascript/array_tosource.htm)代表对象的源代码 |
| 18 | [种类（）](/javascript/array_sort.htm)对数组的元素进行排序。 |
| 19 | [拼接（）](/javascript/array_splice.htm)添加和/或删除数组中的元素。 |
| 20 | [toString()](/javascript/array_tostring.htm)返回表示数组及其元素的字符串。 |
| 21 | [取消移位（）](/javascript/array_unshift.htm)将一个或多个元素添加到数组的前面并返回数组的新长度。 |

## 日期方法

以下是每种方法及其描述的列表。

| 先生。 | 方法及说明 |
| 1 | [日期（）](/javascript/date_date.htm)返回今天的日期和时间 |
| 2 | [获取日期()](/javascript/date_getdate.htm)根据当地时间返回指定日期所在月份的第几天。 |
| 3 | [获取日期()](/javascript/date_getday.htm)根据当地时间返回指定日期是星期几。 |
| 4 | [获取完整年份()](/javascript/date_getfullyear.htm)根据当地时间返回指定日期的年份。 |
| 5 | [获取时间()](/javascript/date_gethours.htm)根据当地时间返回指定日期的小时。 |
| 6 | [获取毫秒()](/javascript/date_getmilliseconds.htm)根据当地时间返回指定日期的毫秒数。 |
| 7 | [获取分钟数()](/javascript/date_getminutes.htm)根据当地时间返回指定日期的分钟。 |
| 8 | [获取月份()](/javascript/date_getmonth.htm)根据当地时间返回指定日期的月份。 |
| 9 | [获取秒数()](/javascript/date_getseconds.htm)根据当地时间返回指定日期的秒数。 |
| 10 | [获取时间()](/javascript/date_gettime.htm)返回指定日期的数值，作为自 1970 年 1 月 1 日 00:00:00 UTC 以来的毫秒数。 |
| 11 | [获取时区偏移()](/javascript/date_gettimezoneoffset.htm)返回当前区域设置的时区偏移量（以分钟为单位）。 |
| 12 | [获取UTCDate()](/javascript/date_getutcdate.htm)根据世界时间返回指定日期的月份中的第几天（日期）。 |
| 13 | [获取UTCDay()](/javascript/date_getutcday.htm)根据通用时间返回指定日期中的星期几。 |
| 14 | [获取UTCFullYear()](/javascript/date_getutcfullyear.htm)根据通用时间返回指定日期的年份。 |
| 15 | [获取UTC时间()](/javascript/date_getutchours.htm)根据通用时间返回指定日期的小时数。 |
| 16 | [获取UTC毫秒()](/javascript/date_getutcmilliseconds.htm)根据世界时间返回指定日期的毫秒数。 |
| 17 号 | [获取 UTC 分钟()](/javascript/date_getutcminutes.htm)根据通用时间返回指定日期的分钟。 |
| 18 | [获取UTC月份()](/javascript/date_getutcmonth.htm)根据通用时间返回指定日期的月份。 |
| 19 | [获取UTC秒数()](/javascript/date_getutcseconds.htm)根据通用时间返回指定日期的秒数。 |
| 20 | [获取年份()](/javascript/date_getyear.htm)**已弃用**- 根据当地时间返回指定日期的年份。请改用 getFullYear。 |
| 21 | [设置日期（）](/javascript/date_setdate.htm)根据当地时间设置指定日期的月份日期。 |
| 22 | [设置完整年份()](/javascript/date_setfullyear.htm)根据当地时间设置指定日期的全年。 |
| 23 | [设置时间()](/javascript/date_sethours.htm)根据当地时间设置指定日期的小时数。 |
| 24 | [设置毫秒()](/javascript/date_setmilliseconds.htm)根据当地时间设置指定日期的毫秒数。 |
| 25 | [设置分钟数()](/javascript/date_setminutes.htm)根据当地时间设置指定日期的分钟。 |
| 26 | [设置月份()](/javascript/date_setmonth.htm)根据当地时间设置指定日期的月份。 |
| 27 | [设置秒数()](/javascript/date_setseconds.htm)根据当地时间设置指定日期的秒数。 |
| 28 | [设置时间（）](/javascript/date_settime.htm)将 Date 对象设置为自 1970 年 1 月 1 日 00:00:00 UTC 以来以毫秒数表示的时间。 |
| 29 | [设置UTCDate()](/javascript/date_setutcdate.htm)根据通用时间设置指定日期的月份日期。 |
| 30 | [设置UTCFullYear()](/javascript/date_setutcfullyear.htm)根据通用时间设置指定日期的全年。 |
| 31 | [设置UTC时间()](/javascript/date_setutchours.htm)根据通用时间设置指定日期的小时。 |
| 32 | [设置UTC毫秒()](/javascript/date_setutcmilliseconds.htm)根据通用时间设置指定日期的毫秒数。 |
| 33 | [设置 UTC 分钟()](/javascript/date_setutcminutes.htm)根据通用时间设置指定日期的分钟。 |
| 34 | [设置UTC月份()](/javascript/date_setutcmonth.htm)根据通用时间设置指定日期的月份。 |
| 35 | [设置UTC秒()](/javascript/date_setutcseconds.htm)根据通用时间设置指定日期的秒数。 |
| 36 | [设置年份()](/javascript/date_setyear.htm)**已弃用 -**根据当地时间设置指定日期的年份。请改用 setFullYear。 |
| 37 | [toDateString()](/javascript/date_todatestring.htm)以人类可读的字符串形式返回日期的“日期”部分。 |
| 38 | [到GMT字符串()](/javascript/date_togmtstring.htm)**已弃用 -**使用 Internet GMT 约定将日期转换为字符串。请改用 toUTCString。 |
| 39 | [toLocaleDateString()](/javascript/date_tolocaledatestring.htm)使用当前区域设置的约定，以字符串形式返回日期的“日期”部分。 |
| 40 | [toLocaleFormat()](/javascript/date_tolocaleformat.htm)使用格式字符串将日期转换为字符串。 |
| 41 | [toLocaleString()](/javascript/date_tolocalestring.htm)使用当前区域设置的约定将日期转换为字符串。 |
| 42 | [toLocaleTimeString()](/javascript/date_tolocaletimestring.htm)使用当前区域设置的约定，以字符串形式返回日期的“时间”部分。 |
| 43 | [源（）](/javascript/date_tosource.htm)返回一个字符串，表示等效 Date 对象的源；您可以使用该值来创建一个新对象。 |
| 44 | [toString()](/javascript/date_tostring.htm)返回表示指定 Date 对象的字符串。 |
| 45 | [toTimeString()](/javascript/date_totimestring.htm)以人类可读的字符串形式返回日期的“时间”部分。 |
| 46 | [toUTCString()](/javascript/date_toutcstring.htm)使用通用时间约定将日期转换为字符串。 |
| 47 | [的价值（）](/javascript/date_valueof.htm)返回 Date 对象的原始值。 |

## 日期静态方法

除了前面列出的许多实例方法之外，Date 对象还定义了两个静态方法。这些方法是通过 Date() 构造函数本身调用的 -

| 先生。 | 方法及说明 |
| 1 | [日期.parse( )](/javascript/date_parse.htm)解析日期和时间的字符串表示形式并返回该日期的内部毫秒表示形式。 |
| 2 | [日期.UTC( )](/javascript/date_utc.htm)返回指定 UTC 日期和时间的毫秒表示形式。 |

## 数学方法

以下是每种方法及其描述的列表。

| 先生。 | 方法及说明 |
| 1 | [绝对值()](/javascript/math_abs.htm)返回数字的绝对值。 |
| 2 | [acos()](/javascript/math_acos.htm)返回数字的反余弦（以弧度为单位）。 |
| 3 | [阿辛（）](/javascript/math_asin.htm)返回数字的反正弦（以弧度为单位）。 |
| 4 | [晒黑（）](/javascript/math_atan.htm)返回数字的反正切（以弧度为单位）。 |
| 5 | [阿坦2()](/javascript/math_atan2.htm)返回其参数商的反正切值。 |
| 6 | [天花板（）](/javascript/math_ceil.htm)返回大于或等于数字的最小整数。 |
| 7 | [余弦()](/javascript/math_cos.htm)返回数字的余弦。 |
| 8 | [指数（）](/javascript/math_exp.htm)返回 E ^N，其中 N 是参数，E 是欧拉常数，即自然对数的底数。 |
| 9 | [地面（）](/javascript/math_floor.htm)返回小于或等于数字的最大整数。 |
| 10 | [日志（）](/javascript/math_log.htm)返回数字的自然对数（以 E 为底）。 |
| 11 | [最大限度（）](/javascript/math_max.htm)返回零个或多个数字中最大的一个。 |
| 12 | [分钟（）](/javascript/math_min.htm)返回零个或多个数字中的最小值。 |
| 13 | [战俘（）](/javascript/math_pow.htm)返回指数幂的底数，即底指数。 |
| 14 | [随机的（）](/javascript/math_random.htm)返回 0 到 1 之间的伪随机数。 |
| 15 | [圆形的（）](/javascript/math_round.htm)返回四舍五入到最接近的整数的数字值。 |
| 16 | [罪（）](/javascript/math_sin.htm)返回数字的正弦值。 |
| 17 号 | [开方（）](/javascript/math_sqrt.htm)返回数字的平方根。 |
| 18 | [正切（）](/javascript/math_tan.htm)返回数字的正切值。 |
| 19 | [源（）](/javascript/math_tosource.htm)返回字符串“Math”。 |

## 正则表达式方法

以下是每种方法及其描述的列表。

| 先生。 | 方法及说明 |
| 1 | [执行（）](/javascript/regexp_exec.htm)在其字符串参数中执行匹配搜索。 |
| 2 | [测试（）](/javascript/regexp_test.htm)测试其字符串参数是否匹配。 |
| 3 | [源（）](/javascript/regexp_tosource.htm)返回表示指定对象的对象字面量；您可以使用该值来创建一个新对象。 |
| 4 | [toString()](/javascript/regexp_tostring.htm)返回表示指定对象的字符串。 |