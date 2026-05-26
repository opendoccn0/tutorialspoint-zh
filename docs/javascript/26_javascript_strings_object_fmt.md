# JavaScript - The Strings Object

`String`对象让你能够处理一系列字符；它用许多辅助方法包装了JavaScript的字符串原始数据类型。

由于JavaScript会自动在字符串原始值和`String`对象之间转换，你可以在字符串原始值上调用`String`对象的任何辅助方法。

### Syntax

使用以下语法创建`String`对象：

```
var val = new String(string);
```

`String`参数是经过正确编码的一系列字符。

## String Properties

以下是`String`对象的属性及其描述。

| Sr.No. | Property & Description |
| --- | --- |
| 1 | [`constructor`](/javascript/string_constructor.htm) 返回创建该对象的`String`函数的引用。 |
| 2 | [`length`](/javascript/string_length.htm) 返回字符串的长度。 |
| 3 | [`prototype`](/javascript/object_prototype.htm) `prototype`属性允许你向对象添加属性和方法。 |

在以下部分中，我们将通过一些示例来演示`String`属性的用法。

## String Methods

以下是`String`对象中可用的方法及其描述。

| Sr.No. | Method & Description |
| --- | --- |
| 1 | [`charAt()`](/javascript/string_charat.htm) 返回指定索引处的字符。 |
| 2 | [`charCodeAt()`](/javascript/string_charcodeat.htm) 返回一个数字，表示给定索引处字符的Unicode值。 |
| 3 | [`concat()`](/javascript/string_concat.htm) 组合两个字符串的文本并返回一个新字符串。 |
| 4 | [`indexOf()`](/javascript/string_indexof.htm) 返回在调用`String`对象中第一次出现指定值的索引，如果未找到则返回-1。 |
| 5 | [`lastIndexOf()`](/javascript/string_lastindexof.htm) 返回在调用`String`对象中最后一次出现指定值的索引，如果未找到则返回-1。 |
| 6 | [`localeCompare()`](/javascript/string_localecompare.htm) 返回一个数字，指示参考字符串在排序顺序中是在给定字符串之前、之后还是相同。 |
| 7 | [`match()`](/javascript/string_match.htm) 用于将正则表达式与字符串进行匹配。 |
| 8 | [`replace()`](/javascript/string_replace.htm) 用于查找正则表达式和字符串之间的匹配项，并用新子串替换匹配的子串。 |
| 9 | [`search()`](/javascript/string_search.htm) 执行正则表达式与指定字符串之间的匹配搜索。 |
| 10 | [`slice()`](/javascript/string_slice.htm) 提取字符串的一部分并返回一个新字符串。 |
| 11 | [`split()`](/javascript/string_split.htm) 通过将字符串分隔为子串，将`String`对象拆分为字符串数组。 |
| 12 | [`substr()`](/javascript/string_substr.htm) 返回字符串中从指定位置开始、长度为指定字符数的字符。 |
| 13 | [`substring()`](/javascript/string_substring.htm) 返回字符串中两个索引之间的字符。 |
| 14 | [`toLocaleLowerCase()`](/javascript/string_tolocalelowercase.htm) 在考虑当前区域设置的情况下，将字符串中的字符转换为小写。 |
| 15 | [`toLocaleUpperCase()`](/javascript/string_tolocaleuppercase.htm) 在考虑当前区域设置的情况下，将字符串中的字符转换为大写。 |
| 16 | [`toLowerCase()`](/javascript/string_tolowercase.htm) 返回转换为小写的调用字符串值。 |
| 17 | [`toString()`](/javascript/string_tostring.htm) 返回表示指定对象的字符串。 |
| 18 | [`toUpperCase()`](/javascript/string_touppercase.htm) 返回转换为大写的调用字符串值。 |
| 19 | [`valueOf()`](/javascript/string_valueof.htm) 返回指定对象的原始值。 |

## String HTML Wrappers

以下是返回一个副本，该字符串被包裹在适当HTML标签中的方法列表。

| Sr.No. | Method & Description |
| --- | --- |
| 1 | [`anchor()`](/javascript/string_anchor.htm) 创建一个用作超文本目标的HTML锚点。 |
| 2 | [`big()`](/javascript/string_big.htm) 创建一个以大字体显示的字符串，如同它在`<big>`标签中一样。 |
| 3 | [`blink()`](/javascript/string_blink.htm) 创建一个闪烁的字符串，如同它在`<blink>`标签中一样。 |
| 4 | [`bold()`](/javascript/string_bold.htm) 创建一个以粗体显示的字符串，如同它在`<b>`标签中一样。 |
| 5 | [`fixed()`](/javascript/string_fixed.htm) 使字符串以固定间距字体显示，如同它在`<tt>`标签中一样。 |
| 6 | [`fontcolor()`](/javascript/string_fontcolor.htm) 使字符串以指定颜色显示，如同它在`<font color="color">`标签中一样。 |
| 7 | [`fontsize()`](/javascript/string_fontsize.htm) 使字符串以指定字体大小显示，如同它在`<font size="size">`标签中一样。 |
| 8 | [`italics()`](/javascript/string_italics.htm) 使字符串显示为斜体，如同它在`<i>`标签中一样。 |
| 9 | [`link()`](/javascript/string_link.htm) 创建一个请求另一个URL的HTML超文本链接。 |
| 10 | [`small()`](/javascript/string_small.htm) 使字符串以小字体显示，如同它在`<small>`标签中一样。 |
| 11 | [`strike()`](/javascript/string_strike.htm) 使字符串显示为删除线文本，如同它在`<strike>`标签中一样。 |
| 12 | [`sub()`](/javascript/string_sub.htm) 使字符串显示为下标，如同它在`<sub>`标签中一样。 |
| 13 | [`sup()`](/javascript/string_sup.htm) 使字符串显示为上标，如同它在`<sup>`标签中一样。 |

在以下部分中，我们将通过一些示例来演示`String`方法的用法。