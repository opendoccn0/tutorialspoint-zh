# C - 基本语法

您已经了解了 C 程序的基本结构，因此很容易理解 C 编程语言的其他基本构建块。

## C 中的令牌

一个 C 程序由各种标记组成，标记可以是关键字、标识符、常量、字符串文字或符号。例如，以下 C 语句由五个标记组成：

```
printf("Hello, World! \n");
```

各个令牌是：

```
printf
(
   "Hello, World! \n"
)
;
```

## 分号

在 C 程序中，分号是语句终止符。也就是说，每个单独的语句必须以分号结束。它表示一个逻辑实体的结束。

下面给出两种不同的说法：

```
printf("Hello, World! \n");
return 0;
```

## 注释

注释就像 C 程序中的帮助文本一样，它们会被编译器忽略。它们以 `/*` 开头并以字符 `*/` 结尾，如下所示：

```
/* my first program in C */
```

注释中不能有注释，并且注释不会出现在字符串或字符文本中。

## 标识符

一个 C 标识符是用于标识变量、函数或任何其他用户定义项的名称。标识符以字母 `A` 到 `Z`、`a` 到 `z` 或下划线 `_` 开头，后跟零个或多个字母、下划线和数字（`0` 到 `9`）。

C 不允许在标识符中使用标点符号，例如 `@`、`$` 和 `%`。C 是一种`区分大小写`的编程语言。因此，`Manpower`和`manpower`是 C 中两个不同的标识符。以下是可接受的标识符的一些示例：

```
mohd       zara    abc   move_name  a_123
myname50   _temp   j     a23b9      retVal
```

## 关键字

下面的列表显示了 C 中的保留字。这些保留字不能用作常量、变量或任何其他标识符名称。

| auto       | else     | long     | switch   |
| break      | enum     | register | typedef  |
| case       | extern   | return   | union    |
| char       | float    | short    | unsigned |
| const      | for      | signed   | void     |
| continue   | goto     | sizeof   | volatile |
| default    | if       | static   | while    |
| do         | int      | struct   | _Packed  |
| double     |          |          |          |

## C 中的空白

仅包含空格（可能带有注释）的行称为空行，C 编译器完全忽略它。

空白是 C 语言中用来描述空白、制表符、换行符和注释的术语。空格将语句的一部分与另一部分分隔开，并使编译器能够识别语句中一个元素（例如 `int`）的结束位置和下一个元素的开始位置。因此，在以下声明中：

```
int age;
```

`int` 和 `age` 之间必须至少有一个空白字符（通常是空格），以便编译器能够区分它们。另一方面，在以下声明中：

```
fruit = apples + oranges;   // get the total fruit
```

`fruit` 和 `=` 之间或 `=` 和 `apples` 之间不需要空格字符，但如果您希望提高可读性，可以自由地包含一些空格字符。