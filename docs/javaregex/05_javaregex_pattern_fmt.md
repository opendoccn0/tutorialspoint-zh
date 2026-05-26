# Java 正则表达式 - 模式类

## 介绍

`java.util.regex.Pattern`类表示正则表达式的编译表示。

## 类声明

以下是`java.util.regex.Pattern`类的声明-

```
public final class Pattern
   extends Object
      implements Serializable
```

## 字段

以下是`java.util.regex.Pattern`类的字段-

*   `static int CANON_EQ` - 启用规范等效。
*   `static int CASE_INSENSITIVE` - 启用不区分大小写的匹配。
*   `static int COMMENTS` - 允许模式中的空格和注释。
*   `static int DOTALL` - 启用 dotall 模式。
*   `static int LITERAL` - 启用模式的文字解析。
*   `static int MULTILINE` - 启用多行模式。
*   `static int UNICODE_CASE` - 启用 Unicode 感知大小写折叠。
*   `static int UNICODE_CHARACTER_CLASS` - 启用预定义字符类和 POSIX 字符类的 Unicode 版本。
*   `static int UNIX_LINES` - 启用 Unix 线路模式。

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`Pattern compile(String regex)`](/javaregex/javaregex_pattern_compile.htm)将给定的正则表达式编译为模式。 |
| 2 | [`Pattern compile(String regex, int flags)`](/javaregex/javaregex_pattern_compile1.htm)将给定的正则表达式编译为具有给定标志的模式。 |
| 3 | [`int flags()`](/javaregex/javaregex_pattern_flags.htm)返回此模式的匹配标志。 |
| 4 | [`Matcher matcher(CharSequence input)`](/javaregex/javaregex_pattern_matcher.htm)创建一个匹配器，将给定的输入与此模式进行匹配。 |
| 5 | [`static boolean matches(String regex, CharSequence input)`](/javaregex/javaregex_pattern_matches.htm)编译给定的正则表达式并尝试将给定的输入与其进行匹配。 |
| 6 | [`String pattern()`](/javaregex/javaregex_pattern_pattern.htm)返回编译此模式的正则表达式。 |
| 7 | [`static String quote(String s)`](/javaregex/javaregex_pattern_quote.htm)返回指定字符串的文字模式字符串。 |
| 8 | [`String[] split(CharSequence input)`](/javaregex/javaregex_pattern_split.htm)围绕此模式的匹配拆分给定的输入序列。 |
| 9 | [`String[] split(CharSequence input, int limit)`](/javaregex/javaregex_pattern_split1.htm)围绕此模式的匹配拆分给定的输入序列。 |
| 10 | [`String toString()`](/javaregex/javaregex_pattern_tostring.htm)返回此模式的字符串表示形式。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.lang.Object`