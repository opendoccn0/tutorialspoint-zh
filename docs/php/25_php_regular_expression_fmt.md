# PHP - 正则表达式

正则表达式只不过是字符本身的序列或模式。它们为模式匹配功能提供了基础。

使用正则表达式，您可以在另一个字符串中搜索特定字符串，可以用一个字符串替换另一个字符串，还可以将一个字符串拆分为许多块。

PHP 提供了两组特定于正则表达式的函数，每组都对应于某种类型的正则表达式。您可以根据自己的舒适度使用其中任何一个。

*   POSIX 正则表达式
*   PERL 风格正则表达式

## POSIX 正则表达式

POSIX 正则表达式的结构与典型算术表达式的结构没有什么不同：各种元素（运算符）组合起来形成更复杂的表达式。

最简单的正则表达式是匹配字符串（例如 `g`、`haggle` 或 `bag`）内的单个字符（例如 `g`）。

让我们解释一下 POSIX 正则表达式中使用的几个概念。接下来我们将为您介绍正则表达式相关的函数。

### 括号

在正则表达式上下文中使用时，方括号 (`[]`) 具有特殊含义。它们用于查找一系列字符。

| 先生编号 | 表达与描述 |
| :--- | :--- |
| 1 | `[0-9]` 它匹配 0 到 9 之间的任何十进制数字。 |
| 2 | `[az]` 它匹配从小写 a 到小写 z 的任何字符。 |
| 3 | `[AZ]` 它匹配从大写 A 到大写 Z 的任何字符。 |
| 4 | `[aZ]` 它匹配从小写 a 到大写 Z 的任何字符。 |

上面显示的范围是一般范围；您还可以使用范围 `[0-3]` 匹配从 0 到 3 的任何十进制数字，或使用范围 `[bv]` 匹配从 b 到 v 的任何小写字符。

### 量词

括号内的字符序列和单个字符的频率或位置可以用特殊字符来表示。每个特殊字符都有特定的含义。`+`, `*`, `?`, `{int. range}` 和 `$` 标志都遵循字符序列。

| 先生编号 | 表达与描述 |
| :--- | :--- |
| 1 | `p+` 它匹配任何至少包含一个 `p` 的字符串。 |
| 2 | `p*` 它匹配任何包含零个或多个 `p` 的字符串。 |
| 3 | `p?` 它匹配任何包含零个或一个 `p` 的字符串。 |
| 4 | `p{N}` 它匹配任何包含 `N` 个 `p` 序列的字符串 |
| 5 | `p{2,3}` 它匹配任何包含两个或三个 `p` 序列的字符串。 |
| 6 | `p{2,}` 它匹配任何包含至少两个 `p` 的序列的字符串。 |
| 7 | `p$` 它匹配任何末尾带有 `p` 的字符串。 |
| 8 | `^p` 它匹配任何以 `p` 开头的字符串。 |

### 例子

以下示例将清除您有关匹配字符的概念。

| 先生编号 | 表达与描述 |
| :--- | :--- |
| 1 | `[^a-zA-Z]` 它匹配不包含从 a 到 z 和 A 到 Z 范围内的任何字符的任何字符串。 |
| 2 | `p.p` 它匹配任何包含 `p` 的字符串，后跟任何字符，然后再跟另一个 `p`。 |
| 3 | `^.{2}$` 它匹配任何包含两个字符的字符串。 |
| 4 | `<b>(.*)</b>` 它匹配 `<b>` 和 `</b>` 中包含的任何字符串。 |
| 5 | `php*` 它匹配任何包含 `ap` 后跟零个或多个 `php` 序列实例的字符串。 |

### 预定义的字符范围

为了方便您的编程，可以使用多个预定义的字符范围（也称为字符类）。字符类指定整个字符范围，例如字母表或整数集 -

| 先生编号 | 表达与描述 |
| :--- | :--- |
| 1 | `[[:alpha:]]` 它匹配包含字母字符 `aA` 到 `zZ` 的任何字符串。 |
| 2 | `[[:digit:]]` 它匹配任何包含数字 0 到 9 的字符串。 |
| 3 | `[[:alnum:]]` 它匹配包含字母数字字符 `aA` 到 `zZ` 以及 0 到 9 的任何字符串。 |
| 4 | `[[:space:]]` 它匹配任何包含空格的字符串。 |

## PHP 的 Regexp POSIX 函数

PHP 目前提供了七个使用 POSIX 风格的正则表达式搜索字符串的函数 -

| 先生编号 | 功能说明 |
| :--- | :--- |
| 1 | [`ereg()`](/php/php_ereg.htm) `ereg()` 函数在 `string` 指定的字符串中搜索由 `pattern` 指定的字符串，如果找到模式则返回 `true`，否则返回 `false`。 |
| 2 | [`ereg_replace()`](/php/php_ereg_replace.htm) `ereg_replace()` 函数搜索由 `pattern` 指定的字符串，如果找到则用 `replacement` 替换模式。 |
| 3 | [`eregi()`](/php/php_eregi.htm) `eregi()` 函数在整个由 `pattern` 指定的字符串中搜索由 `string` 指定的字符串。搜索不区分大小写。 |
| 4 | [`eregi_replace()`](/php/php_eregi_replace.htm) `eregi_replace()` 函数的操作与 `ereg_replace()` 完全相同，只是在字符串中搜索模式不区分大小写。 |
| 5 | [`split()`](/php/php_split.htm) `split()` 函数将字符串划分为多个元素，每个元素的边界基于字符串中 `pattern` 的出现。 |
| 6 | [`spliti()`](/php/php_spliti.htm) `spliti()` 函数的操作方式与其兄弟 `split()` 完全相同，只是它不区分大小写。 |
| 7 | [`sql_regcase()`](/php/php_sql_regcase.htm) `sql_regcase()` 函数可以被认为是一个实用函数，它将输入参数字符串中的每个字符转换为包含两个字符的括号表达式。 |

## PERL 风格正则表达式

Perl 风格的正则表达式与其 POSIX 对应的正则表达式类似。POSIX 语法几乎可以与 Perl 风格的正则表达式函数互换使用。事实上，您可以使用上一 POSIX 部分中介绍的任何量词。

让我们解释一下 PERL 正则表达式中使用的几个概念。接下来我们将为您介绍正则表达式相关的函数。

### 元字符

元字符只是一个字母字符，前面有一个反斜杠，其作用是赋予组合特殊的含义。

例如，您可以使用 `\d` 元字符搜索大笔金额：`/([\d]+)000/`，这里 `\d` 将搜索任何数字字符字符串。

以下是可在 PERL 样式正则表达式中使用的元字符列表。

```
Character		Description
.              a single character
\s             a whitespace character (space, tab, newline)
\S             non-whitespace character
\d             a digit (0-9)
\D             a non-digit
\w             a word character (a-z, A-Z, 0-9, _)
\W             a non-word character
[aeiou]        matches a single character in the given set
[^aeiou]       matches a single character outside the given set
(foo|bar|baz)  matches any of the alternatives specified
```

### 修饰符

有几个修饰符可以使您使用正则表达式变得更加容易，例如区分大小写、多行搜索等。

```
Modifier	Description
i 	Makes the match case insensitive
m 	Specifies that if the string has newline or carriage
	return characters, the ^ and $ operators will now
	match against a newline boundary, instead of a
	string boundary
o 	Evaluates the expression only once
s 	Allows use of . to match a newline character
x 	Allows you to use white space in the expression for clarity
g 	Globally finds all matches
cg 	Allows a search to continue even after a global match fails
```

## PHP 的 Regexp PERL 兼容函数

PHP 提供以下函数来使用 Perl 兼容的正则表达式搜索字符串 -

| 先生编号 | 功能说明 |
| :--- | :--- |
| 1 | [`preg_match()`](/php/php_preg_match.htm) `preg_match()` 函数在字符串中搜索模式，如果模式存在则返回 `true`，否则返回 `false`。 |
| 2 | [`preg_match_all()`](/php/php_preg_match_all.htm) `preg_match_all()` 函数匹配字符串中所有出现的模式。 |
| 3 | [`preg_replace()`](/php/php_preg_replace.htm) `preg_replace()` 函数的操作与 `ereg_replace()` 类似，只是可以在模式和替换输入参数中使用正则表达式。 |
| 4 | [`preg_split()`](/php/php_preg_split.htm) `preg_split()` 函数的操作与 `split()` 完全相同，只是接受正则表达式作为模式的输入参数。 |
| 5 | [`preg_grep()`](/php/php_preg_grep.htm) `preg_grep()` 函数搜索 `input_array` 的所有元素，返回与正则表达式模式匹配的所有元素。 |
| 6 | [`preg_quote()`](/php/php_preg_quote.htm) 引用正则表达式字符 |