# Groovy - 字符串

在 Groovy 中，字符串文字是通过将字符串文本括在引号中来构造的。

Groovy 提供了多种表示字符串文字的方法。Groovy 中的字符串可以用单引号 (`'`)、双引号 (`"`) 或三引号 (`"""`) 括起来。此外，用三引号括起来的 Groovy 字符串可以跨越多行。

以下是 Groovy 中字符串的使用示例 -

[现场演示](http://tpcg.io/LOkkzU)
```groovy
class Example { 
   static void main(String[] args) { 
      String a = 'Hello Single'; 
      String b = "Hello Double"; 
      String c = "'Hello Triple" + "Multiple lines'";

      println(a); 
      println(b); 
      println(c); 
   } 
}
```

当我们运行上面的程序时，我们将得到以下结果 -

```
Hello Single 
Hello Double 
'Hello TripleMultiple lines'
```

## 字符串索引

Groovy 中的字符串是有序的字符序列。字符串中的单个字符可以通过其位置来访问。这是由索引位置给出的。

字符串索引从零开始，以比字符串长度小一结束。Groovy 还允许负索引从字符串末尾开始倒数。

以下是在 Groovy 中使用字符串索引的示例 -

[现场演示](http://tpcg.io/Y0Okru)
```groovy
class Example { 
   static void main(String[] args) { 
      String sample = "Hello world"; 
      println(sample[4]); // Print the 5 character in the string

      //Print the 1st character in the string starting from the back 
      println(sample[-1]); 
      println(sample[1..2]);//Prints a string starting from Index 1 to 2 
      println(sample[4..2]);//Prints a string starting from Index 4 back to 2
   } 
}
```

当我们运行上面的程序时，我们将得到以下结果 -

```
o 
d 
el 
oll
```

## 基本字符串操作

首先我们来学习groovy中的基本字符串操作。下面给出了它们。

| 编号 | 字符串操作及说明 |
| --- | --- |
| 1 | [两个字符串的连接](/groovy/groovy_concatenation_of_two_strings.htm)字符串的连接可以通过简单的`+`运算符来完成。 |
| 2 | [字符串重复](/groovy/groovy_string_repetition.htm)字符串的重复可以通过简单的`*`运算符来完成。 |
| 3 | [字符串长度](/groovy/groovy_string_length.htm)字符串的长度由字符串的`length()`方法确定。 |

## 字符串方法

以下是 `String` 类支持的方法列表。

| 编号 | 方法与说明 |
| --- | --- |
| 1 | [center()](/groovy/groovy_center.htm)返回一个长度为 `numberOfChars` 的新字符串，由左侧和右侧填充空格字符的接收者组成。 |
| 2 | [compareToIgnoreCase()](/groovy/groovy_comparetoignorecase.htm)按字典顺序比较两个字符串，忽略大小写差异。 |
| 3 | [concat()](/groovy/groovy_concat.htm)将指定的字符串连接到该字符串的末尾。 |
| 4 | [eachMatch()](/groovy/groovy_eachmatch.htm)处理给定字符串的每个正则表达式组（请参阅下一节）匹配的子字符串。 |
| 5 | [endsWith()](/groovy/groovy_endswith.htm)测试该字符串是否以指定后缀结尾。 |
| 6 | [equalsIgnoreCase()](/groovy/groovy_equalsignorecase.htm)将此字符串与另一个字符串进行比较，忽略大小写。 |
| 7 | [getAt()](/groovy/groovy_getat.htm)它返回索引位置处的字符串值 |
| 8 | [indexOf()](/groovy/groovy_indexof.htm)返回此字符串中指定子字符串第一次出现的索引。 |
| 9 | [matches()](/groovy/groovy_matches.htm)它输出字符串是否与给定的正则表达式匹配。 |
| 10 | [minus()](/groovy/groovy_minus.htm)删除字符串的值部分。 |
| 11 | [next()](/groovy/groovy_next.htm)该方法由 `String` 类的 `++` 运算符调用。它增加给定字符串中的最后一个字符。 |
| 12 | [padLeft()](/groovy/groovy_padleft.htm)用左侧附加的空格填充字符串。 |
| 13 | [padRight()](/groovy/groovy_padright.htm)用右侧附加的空格填充字符串。 |
| 14 | [plus()](/groovy/groovy_plus.htm)追加一个字符串 |
| 15 | [previous()](/groovy/groovy_previous.htm)此方法由 `CharSequence` 的 `--` 运算符调用。 |
| 16 | [replaceAll()](/groovy/groovy_replaceall.htm)用该文本的闭包结果替换所有出现的捕获组。 |
| 17 | [reverse()](/groovy/groovy_strings_reverse.htm)创建一个与该字符串相反的新字符串。 |
| 18 | [split()](/groovy/groovy_split.htm)围绕给定正则表达式的匹配项拆分此字符串。 |
| 19 | [substring()](/groovy/groovy_substring.htm)返回一个新字符串，它是此字符串的子字符串。 |
| 20 | [toUpperCase()](/groovy/groovy_touppercase.htm)将此字符串中的所有字符转换为大写。 |
| 21 | [toLowerCase()](/groovy/groovy_tolowercase.htm)将此字符串中的所有字符转换为小写。 |