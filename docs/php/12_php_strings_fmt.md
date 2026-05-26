# PHP-字符串

它们是字符序列，例如“PHP 支持字符串操作”。

注意- 函数参考[PHP 字符串函数](http://in.php.net/manual/en/ref.strings.php)中给出了内置字符串函数

以下是字符串的有效示例

```php
$string_1 = "This is a string in double quotes";
$string_2 = "This is a somewhat longer, singly quoted string";
$string_39 = "This string has thirty-nine characters";
$string_0 = ""; // a string with zero characters
```

单引号字符串几乎按字面意思处理，而双引号字符串则用变量的值替换变量，并专门解释某些字符序列。

[现场演示](http://tpcg.io/HrkTJX)

```php
<?php
   $variable = "name";
   $literally = 'My $variable will not print!\\n';

   print($literally);
   print "<br />";

   $literally = "My $variable will print!\\n";

   print($literally);
?>
```

这将产生以下结果 -

```
My $variable will not print!\n
My name will print!\n
```

对字符串长度没有人为限制 - 在可用内存的范围内，您应该能够创建任意长的字符串。

由双引号分隔的字符串（如“this”）由 PHP 通过以下两种方式进行预处理 -

*   某些以反斜杠 (`\`) 开头的字符序列被替换为特殊字符
*   变量名称（以 `$` 开头）将替换为其值的字符串表示形式。

转义序列替换是 -

*   `\n` 被换行符替换
*   `\r` 被替换为回车符
*   `\t` 被制表符替换
*   `\$` 被美元符号本身替换 (`$`)
*   `\"` 替换为单双引号 (`"`)
*   `\\` 被替换为单个反斜杠 (`\`)

## 字符串连接运算符

要将两个字符串变量连接在一起，请使用点 (`.`) 运算符 -

[现场演示](http://tpcg.io/u34AP8)

```php
<?php
   $string1="Hello World";
   $string2="1234";

   echo $string1 . " " . $string2;
?>
```

这将产生以下结果 -

```
Hello World 1234
```

如果我们查看上面的代码，您会发现我们使用了串联运算符两次。这是因为我们必须插入第三个字符串。

在两个字符串变量之间，我们添加了一个带有单个字符的字符串（一个空格）来分隔两个变量。

## 使用 `strlen()` 函数

`strlen()` 函数用于查找字符串的长度。

让我们找到字符串“Hello world!”的长度。-

[现场演示](http://tpcg.io/AWhI3x)

```php
<?php
   echo strlen("Hello world!");
?>
```

这将产生以下结果 -

```
12
```

当了解字符串何时结束非常重要时，字符串的长度通常用在循环或其他函数中。（即在循环中，我们希望在字符串中的最后一个字符之后停止循环）

## 使用 `strpos()` 函数

`strpos()` 函数用于搜索字符串或字符串中的字符。

如果在字符串中找到匹配项，该函数将返回第一个匹配项的位置。如果未找到匹配项，则返回 `FALSE`。

让我们看看是否可以在字符串中找到字符串“world” -

[现场演示](http://tpcg.io/76Cq0X)

```php
<?php
   echo strpos("Hello world!","world");
?>
```

这将产生以下结果 -

```
6
```

正如您所看到的，字符串“world”在我们的字符串中的位置是位置 6。它是 6 而不是 7 的原因是字符串中的第一个位置是 0，而不是 1。