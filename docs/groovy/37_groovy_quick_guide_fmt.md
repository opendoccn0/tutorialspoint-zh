# Groovy - 快速指南

## Groovy - 概述

Groovy 是一种基于 Java 平台的面向对象语言。Groovy 1.0 于 2007 年 1 月 2 日发布，当前主要版本为 Groovy 2.4。Groovy 通过 Apache License v 2.0 分发。

### Groovy 的特点

Groovy 具有以下功能 -

*   支持静态和动态类型。
*   支持运算符重载。
*   列表和关联数组的本机语法。
*   对正则表达式的本机支持。
*   对各种标记语言（例如 XML 和 HTML）的本机支持。
*   Groovy 对于 Java 开发人员来说很简单，因为 Java 和 Groovy 的语法非常相似。
*   您可以使用现有的 Java 库。
*   Groovy 扩展了 `java.lang.Object`。

Groovy 的官方网站是 [http://www.groovy-lang.org/](http://www.groovy-lang.org/)

![Groovy 官方网站](img/dfa8d66119686da6ff1f380521fe6db8.png)

## Groovy - 环境

有多种方法可以设置 Groovy 环境。

### 二进制下载和安装

转至链接 [www.groovy-lang.org/download.html](http://www.groovy-lang.org/download.html) 以获取 Windows Installer 部分。单击此选项开始下载 Groovy 安装程序。

![Groovy 环境设置](img/4e2c7fe765cae7f86357f1f68878223b.png)

启动安装程序后，请按照以下步骤完成安装。

**步骤 1** - 选择语言安装程序。

![语言安装程序](img/002c0193d7adfca37283ae6faec2cf6e.png)

**步骤 2** - 单击下一个屏幕中的“下一步”按钮。

![Groovy 2.4.5 设置](img/b3371a61b14b084bbdd12d191cc77206.png)

**步骤 3** - 单击“我同意”按钮。

![许可协议](img/d700c173962663f7ec278b6a1f2815c3.png)

**步骤 4** - 接受默认组件并单击“下一步”按钮。

![选择组件](img/075d9feba8513b21611868a8d2c3ae0a.png)

**步骤 5** - 选择适当的目标文件夹，然后单击“下一步”按钮。

![安装位置](img/33a79a362fd57ec152730c87c0ed5ac7.png)

**步骤 6** - 单击“安装”按钮开始安装。

![开始菜单文件夹](img/716f19901d93014bae3b92a4640e451f.png)

**步骤 7** - 安装完成后，单击“下一步”按钮开始配置。

![安装完成](img/29bfebefc41195068366ccbe1e2d5f67.png)

**步骤 8** - 选择默认选项，然后单击“下一步”按钮。

![环境变量](img/6869e6c0641aba16b881cae8ec4b07da.png)

**步骤 9** - 接受默认文件关联并单击“下一步”按钮。

![文件关联](img/6fecb12494ee855aec5aca6c7f51ae6b.png)

**步骤 10** - 单击“完成”按钮完成安装。

![完成按钮](img/2ca152541732e42b7dcffd83dd1d397d.png)

完成上述步骤后，您就可以启动 `groovy shell`，它是 Groovy 安装的一部分，有助于测试 Groovy 语言的不同方面，而无需拥有成熟的 Groovy 集成开发环境。这可以通过从命令提示符运行命令 `groovysh` 来完成。

![运行命令 Groovysh](img/8edd129c33ddd2d0a0ae37fde8f0e16f.png)

如果您想将 `groovy` 二进制文件包含在 Maven 或 gradle 构建中，您可以添加以下行

### 摇篮

```
'org.codehaus.groovy:groovy:2.4.5'
```

### 梅文

```
<groupId>org.codehaus.groovy</groupId>
<artifactId>groovy</artifactId>
<version>2.4.5</version>
```

## Groovy - 基本语法

为了理解 Groovy 的基本语法，我们首先看一个简单的 Hello World 程序。

### 创建您的第一个 Hello World 程序

创建您的第一个 hello world 程序就像输入以下代码行一样简单 -

[*现场演示*](http://tpcg.io/5axnxb)

```
class Example {
   static void main(String[] args) {
      // Using a simple println statement to print output to the console
      println('Hello World');
   }
}
```

当我们运行上面的程序时，我们将得到以下结果 -

```
Hello World
```

### Groovy 中的导入语句

`import` 语句可用于导入可在代码中使用的其他库的功能。这是通过使用 `import` 关键字来完成的。

以下示例演示如何使用 `MarkupBuilder` 类的简单导入，该类可能是创建 HTML 或 XML 标记最常用的类之一。

```
import groovy.xml.MarkupBuilder
def xml = new MarkupBuilder()
```

默认情况下，Groovy 在您的代码中包含以下库，因此您无需显式导入它们。

```
import java.lang.*
import java.util.*
import java.io.*
import java.net.*

import groovy.lang.*
import groovy.util.*

import java.math.BigInteger
import java.math.BigDecimal
```

### Groovy 中的令牌

标记可以是关键字、标识符、常量、字符串文字或符号。

```
println(“Hello World”);
```

在上面的代码行中，有两个标记，第一个是关键字 `println`，第二个是“Hello World”的字符串文字。

### Groovy 中的评论

注释用于记录您的代码。Groovy 中的注释可以是单行或多行。

单行注释通过在行中的任意位置使用 `//` 来标识。下面显示了一个示例 -

```
class Example {
   static void main(String[] args) {
      // Using a simple println statement to print output to the console
      println('Hello World');
   }
}
```

多行注释在开头用 `/*` 标识，用 `*/` 标识多行注释的结尾。

```
class Example {
   static void main(String[] args) {
      /* This program is the first program
      This program shows how to display hello world */
      println('Hello World');
   }
}
```

### 分号

与 Java 编程语言不同，每个语句末尾后面都没有分号，它是可选的。

[*现场演示*](http://tpcg.io/wpJQ3H)

```
class Example {
   static void main(String[] args) {
      def x = 5
      println('Hello World');
   }
}
```

如果执行上面的程序，`main` 方法中的两条语句都不会生成任何错误。

### 身份标识

标识符用于定义变量、函数或其他用户定义的变量。标识符以字母、美元或下划线开头。他们不能以数字开头。以下是有效标识符的一些示例 -

```
def employeename
def student1
def student_name
```

其中 `def` 是 Groovy 中用于定义标识符的关键字。

以下是如何在 Hello World 程序中使用标识符的代码示例。

```
class Example {
   static void main(String[] args) {
      // One can see the use of a semi-colon after each statement
      def x = 5;
      println('Hello World');
   }
}
```

在上面的例子中，变量 `x` 被用作标识符。

### 关键词

顾名思义，关键字是 Groovy 编程语言中保留的特殊单词。下表列出了 Groovy 中定义的关键字。

| 作为 | 断言 | 休息 | 案件 |
| 抓住 | 班级 | 常量 | 继续 |
| 定义 | 默认 | 做 | 别的 |
| 枚举 | 延伸 | 错误的 | 最后 |
| 为了 | 去 | 如果 | 实施 |
| 进口 | 在 | 实例化 | 界面 |
| 新的 | 拉 | 包裹 | 返回 |
| 极好的 | 转变 | 这 | 扔 |
| 投掷 | 特征 | 真的 | 尝试 |
| 尽管 |  |  |  |

### 空格

空白是 Java 和 Groovy 等编程语言中用来描述空白、制表符、换行符和注释的术语。空格将语句的一部分与另一部分分隔开，并使编译器能够识别语句中某个元素的位置。

**例如，在以下代码示例中，关键字 `def` 和变量 `x` 之间有一个空格。这样编译器就知道 `def` 是需要使用的关键字，`x` 应该是需要定义的变量名。**

```
def x = 5;
```

### 文字

文字是 groovy 中表示固定值的符号。Groovy 语言具有整数、浮点数、字符和字符串的表示法。以下是 Groovy 编程语言中的一些文字示例 -

```
1.45
‘a’
“aa”
```

## Groovy - 数据类型

在任何编程语言中，都需要使用各种变量来存储各种类型的信息。变量只不过是用于存储值的保留内存位置。这意味着当您创建变量时，您会在内存中保留一些空间来存储与该变量关联的值。

您可能喜欢存储各种数据类型的信息，如字符串、字符、宽字符、整数、浮点、布尔值等。操作系统根据变量的数据类型分配内存并决定保留的内容可以存储记忆。

### 内置数据类型

Groovy 提供了多种内置数据类型。以下是 Groovy 中定义的数据类型列表 -

*   **byte** - 用于表示字节值。一个例子是 2。
*   **短**- 用于表示短数字。一个例子是 10。
*   **int** - 用于表示整数。一个例子是 1234。
*   **long** - 用于表示长数字。例如 10000090。
*   **float** - 用于表示 32 位浮点数。一个例子是 12.34。
*   **double** - 用于表示 64 位浮点数，它们是有时可能需要的更长的十进制数表示形式。例如 12.3456565。
*   **char** - 这定义了单个字符文字。一个例子是“a”。
*   **Boolean** - 这表示一个布尔值，可以是 true 或 false。
*   **字符串**- 这些是以字符链的**形式表示的文本文字。**例如“你好世界”。

### 界限值

下表显示了数字和十进制文字的最大允许值。

| 字节 | -128 至 127 |
| 短的 | -32,768 至 32,767 |
| 整数 | -2,147,483,648 至 2,147,483,647 |
| 长的 | -9,223,372,036,854,775,808 至 +9,223,372,036,854,775,807 |
| 漂浮 | 1.40129846432481707e-45 至 3.40282346638528860e+38 |
| 双倍的 | 4.94065645841246544e-324d 至 1.79769313486231570e+308d |

### 数字类

类型 除了原始类型之外，还允许使用以下对象类型（有时称为包装类型） -

*   `java.lang.Byte`
*   `java.lang.Short`
*   `java.lang.Integer`
*   `java.lang.Long`
*   `java.lang.Float`
*   `java.lang.Double`

此外，以下类可用于支持任意精度算术 -

| 姓名 | 描述 | 例子 |
| `java.math.BigInteger` | 不可变的任意精度有符号整数 | 30克 |
| `java.math.BigDecimal` | 不可变的任意精度有符号十进制数 | 3.5克 |

以下代码示例展示了如何使用不同的内置数据类型 -

[*现场演示*](http://tpcg.io/iohPBC)

```
class Example {
   static void main(String[] args) {
      //Example of a int datatype
      int x = 5;

      //Example of a long datatype
      long y = 100L;

      //Example of a floating point datatype
      float a = 10.56f;

      //Example of a double datatype
      double b = 10.5e40;

      //Example of a BigInteger datatype
      BigInteger bi = 30g;

      //Example of a BigDecimal datatype
      BigDecimal bd = 3.5g;

      println(x);
      println(y);
      println(a);
      println(b);
      println(bi);
      println(bd);
   }
}
```

当我们运行上面的程序时，我们将得到以下结果 -

```
10.56
1.05E41
3.5
```

## Groovy - 变量

Groovy 中的变量可以通过两种方式定义：使用数据类型的**本机语法，或者****使用 def 关键字**。对于变量定义，必须显式提供类型名称或使用“def”进行替换。这是 Groovy 解析器所需要的。

如前一章所述，Groovy 中有以下基本变量类型 -

*   **byte** - 用于表示字节值。一个例子是 2。
*   **短**- 用于表示短数字。一个例子是 10。
*   **int** - 用于表示整数。一个例子是 1234。
*   **long** - 用于表示长数字。例如 10000090。
*   **float** - 用于表示 32 位浮点数。一个例子是 12.34。
*   **double** - 用于表示 64 位浮点数，它们是有时可能需要的更长的十进制数表示形式。例如 12.3456565。
*   **char** - 这定义了单个字符文字。一个例子是“a”。
*   **Boolean** - 这表示一个布尔值，可以是 true 或 false。
*   **字符串**- 这些是以字符链的**形式表示的文本文字。**例如“你好世界”。

Groovy 还允许使用其他类型的变量，例如数组、结构和类，我们将在后续章节中看到这些。

### 变量声明

变量声明告诉编译器在何处以及为变量创建存储空间的量。

以下是变量声明的示例 -

[*现场演示*](http://tpcg.io/BQfpaa)

```
class Example {
   static void main(String[] args) {
      // x is defined as a variable
      String x = "Hello";

      // The value of the variable is printed to the console
      println(x);
   }
}
```

当我们运行上面的程序时，我们将得到以下结果 -

```
Hello
```

## 命名变量

变量的名称可以由字母、数字和下划线字符组成。它必须以字母或下划线开头。大小写字母是不同的，因为 Groovy 就像 Java 一样是区分大小写的编程语言。

[现场演示](http://tpcg.io/C1ltlR)
```
class Example { 
   static void main(String[] args) { 
      // Defining a variable in lowercase  
      int x = 5;

      // Defining a variable in uppercase  
      int X = 6; 

      // Defining a variable with the underscore in it's name 
      def _Name = "Joe"; 

      println(x); 
      println(X); 
      println(_Name); 
   } 
}
```

当我们运行上面的程序时，我们将得到以下结果 -
```
Joe 
```

我们可以看到，由于区分大小写，`x`和`X`是两个不同的变量，在第三种情况下，我们可以看到 `_Name` 以下划线开头。

## 打印变量

您可以使用 `println` 函数打印变量的当前值。以下示例展示了如何实现这一点。

[现场演示](http://tpcg.io/WK7YA7)
```
class Example { 
   static void main(String[] args) { 
      //Initializing 2 variables 
      int x = 5; 
      int X = 6; 

      //Printing the value of the variables to the console 
      println("The value of x is " + x + "The value of X is " + X);  
   }
}
```

当我们运行上面的程序时，我们将得到以下结果 -
```
The value of x is 5 The value of X is 6 
```

## Groovy - 运算符

运算符是告诉编译器执行特定数学或逻辑操作的符号。

Groovy 有以下类型的运算符 -
*   算术运算符
*   关系运算符
*   逻辑运算符
*   按位运算符
*   赋值运算符

### 算术运算符

Groovy 语言与任何语言一样支持普通算术运算符。以下是 Groovy 中可用的算术运算符 -

[显示示例](/groovy/groovy_arithmetic_operators.htm)

| 操作员 | 描述 | 例子 |
| :--- | :--- | :--- |
| `+` | 两个操作数相加 | `1 + 2` 将得到 3 |
| `-` | 从第一个操作数中减去第二个操作数 | `2 − 1` 将给出 1 |
| `*` | 两个操作数相乘 | `2 * 2` 将得到 4 |
| `/` | 分子除以分母 | `3 / 2` 将给出 1.5 |
| `%` | 模数运算符和整数/浮点除法后的余数 | `3 % 2` 将给出 1 |
| `++` | 增量运算符用于将操作数的值加 1 | 整数 `x = 5`；`x++`；`x` 将给出 6 |
| `--` | 增量运算符用于将操作数的值减 1 | 整数 `x = 5`；`X - -`；`x` 将给出 4 |

### 关系运算符

关系运算符允许对对象进行比较。以下是 Groovy 中可用的关系运算符 -

[显示示例](/groovy/groovy_relational_operators.htm)

| 操作员 | 描述 | 例子 |
| :--- | :--- | :--- |
| `==` | 测试两个对象之间的相等性 | `2 == 2` 将给出 true |
| `!=` | 测试两个对象之间的差异 | `3 != 2` 将给出 true |
| `<` | 检查左侧对象是否小于右侧操作数。 | `2 < 3` 将给出 true |
| `<=` | 检查左侧对象是否小于或等于右侧操作数。 | `2 <= 3` 将给出 true |
| `>` | 检查左侧对象是否大于右侧操作数。 | `3 > 2` 将给出 true |
| `>=` | 检查左侧对象是否大于或等于右侧操作数。 | `3 >= 2` 将给出 true |

### 逻辑运算符

逻辑运算符用于计算布尔表达式。以下是 Groovy 中可用的逻辑运算符 -

[显示示例](/groovy/groovy_logical_operators.htm)

| 操作员 | 描述 | 例子 |
| :--- | :--- | :--- |
| `&&` | 这是逻辑“与”运算符 | `true && true` 将给出 true |
| `&#124;&#124;` | 这是逻辑“或”运算符 | `true &#124;&#124; true` 将给出 true |
| `!` | 这是逻辑“非”运算符 | `!false` 将给出 true |

### 按位运算符

Groovy 提供了四种按位运算符。以下是 Groovy 中可用的按位运算符 -

[显示示例](/groovy/groovy_bitwise_operators.htm)

| 先生编号 | 运算符及描述 |
| :--- | :--- |
| 1 | `&` 这是按位“与”运算符 |
| 2 | `&#124;` 这是按位“或”运算符 |
| 3 | `^` 这是按位“异或”或异或运算符 |
| 4 | `〜` 这是按位求反运算符 |

这是展示这些运算符的真值表。

| p | q | p & q | p &#124; q | p ^ q |
| :--- | :--- | :--- | :--- | :--- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 |

### 赋值运算符

Groovy 语言还提供赋值运算符。以下是 Groovy 中可用的赋值运算符 -

[显示示例](/groovy/groovy_assignment_operators.htm)

| 操作员 | 描述 | 例子 |
| :--- | :--- | :--- |
| `+=` | 这会将右操作数添加到左操作数，并将结果分配给左操作数。 | 定义 `A = 5` `A+=3` 输出将为 8 |
| `-=` | 这会从左操作数中减去右操作数，并将结果分配给左操作数 | 定义 `A = 5` `A-=3` 输出将为 2 |
| `*=` | 将右操作数与左操作数相乘，并将结果赋给左操作数 | 定义 `A = 5` `A*=3` 输出将为 15 |
| `/=` | 将左操作数除以右操作数，并将结果赋给左操作数 | 定义 `A = 6` `A/=3` 输出将为 2 |
| `%=` | 这使用两个操作数取模并将结果分配给左操作数 | 定义 `A = 5` `A%=3` 输出将为 2 |

### 范围运算符

Groovy 支持范围的概念，并借助 `..` 符号提供范围运算符的符号。下面给出了范围运算符的一个简单示例。

```
def range = 0..5 
```

这只是定义了一个简单的整数范围，存储在一个名为 `range` 的局部变量中，下限为 0，上限为 5。

以下代码片段显示了如何使用各种运算符。

[现场演示](http://tpcg.io/nHfO5r)
```
class Example { 
   static void main(String[] args) { 
      def range = 5..10; 
      println(range); 
      println(range.get(2)); 
   } 
}
```

当我们运行上面的程序时，我们将得到以下结果 -

从 `println` 语句中，您可以看到显示了 `range` 语句中定义的整个数字范围。

`get` 语句用于从定义的范围中获取对象，该对象以索引值作为参数。

```
[5, 6, 7, 8, 9, 10] 
```

### 运算符优先级

下表按优先级顺序列出了所有 groovy 运算符。

| 先生编号 | 运算符和名称 |
| :--- | :--- |
| 1 | `++ -- + -` 预递增/递减、一元加、一元减 |
| 2 | `* / %` 乘、除、模 |
| 3 | `+ -` 加法、减法 |
| 4 | `== != <=>` 等于、不等于、比较 |
| 5 | `&` 二进制/按位和 |
| 6 | `^` 二进制/按位异或 |
| 7 | `&#124;` 二进制/按位或 |
| 8 | `&&` 逻辑和 |
| 9 | `&#124;&#124;` 逻辑或 |
| 10 | `= += -= *= /= %= <<= >>= >>>= &= ^= &#124;=` 各种赋值运算符 |

## Groovy - 循环

到目前为止，我们已经看到了按顺序依次执行的语句。此外，Groovy 中还提供了语句来改变程序逻辑中的控制流。然后它们被分类为我们将详细看到的控制语句流。

| 编号 | 声明和说明 |
| :--- | :--- |
| 1 | [While 语句](/groovy/groovy_while_statement.htm) while 语句的执行方式是首先评估条件表达式（布尔值），如果结果为 true，则执行 while 循环中的语句。 |
| 2 | [对于声明](/groovy/groovy_for_statement.htm) for 语句用于迭代一组值。 |
| 3 | [for-in 语句](/groovy/groovy_forin_statement.htm) for-in 语句用于迭代一组值。 |

### 循环控制语句

| 编号 | 声明和说明 |
| :--- | :--- |
| 1 | [中断声明](/groovy/groovy_break_statement.htm) Break 语句用于改变循环和 switch 语句内的控制流。 |
| 2 | [继续声明](/groovy/groovy_continue_statement.htm) continue 语句是对 break 语句的补充。它的使用仅限于 while 和 for 循环。 |

## Groovy - 决策

决策结构要求程序员指定一个或多个要由程序评估或测试的条件，以及在条件确定为 true 时要执行的一条或多条语句，以及可选的在条件成立时要执行的其他语句。条件被确定为 false。

| 先生。 | 声明和说明 |
| :--- | :--- |
| 1 | [if 语句](/groovy/groovy_if_statement.htm) 该语句的一般工作原理是首先在 if 语句中评估条件。如果条件为真，则执行语句。 |
| 2 | [if/else 语句](/groovy/groovy_if_else_statement.htm) 该语句的一般工作原理是首先在 if 语句中评估条件。如果条件为 true，则执行此后的语句，并在 else 条件之前停止并退出循环。如果条件为 false，则执行 else 语句块中的语句，然后退出循环。 |
| 3 | [嵌套 If 语句](/groovy/groovy_nested_if_statement.htm) 有时需要将多个 if 语句嵌入其中。 |
| 4 | [Switch 语句](/groovy/groovy_switch_statement.htm) 有时，嵌套的 if-else 语句非常常见并且使用频率很高，因此设计了一种更简单的语句，称为 switch 语句。 |
| 5 | [嵌套 Switch 语句](/groovy/groovy_nested_switch_statement.htm) 也可以有一组嵌套的 switch 语句。 |

## Groovy - 方法

Groovy 中的方法是使用返回类型或 `def` 关键字定义的。方法可以接收任意数量的参数。定义参数时不必显式定义类型。可以添加 `public`、`private` 和 `protected` 等修饰符。默认情况下，如果未提供可见性修饰符，则该方法是公共的。

最简单的方法类型是没有参数的方法，如下所示 -
```
def methodName() { 
   //Method code 
}
```

下面是一个简单方法的例子
```
class Example {
   static def DisplayName() {
      println("This is how methods work in groovy");
      println("This is an example of a simple method");
   } 

   static void main(String[] args) {
      DisplayName();
   } 
}
```

在上面的示例中，`DisplayName` 是一个简单的方法，由两个 `println` 语句组成，用于将一些文本输出到控制台。在我们的静态 `main` 方法中，我们只是调用 `DisplayName` 方法。上述方法的输出将是 -
```
This is how methods work in groovy 
This is an example of a simple method
```

### 方法参数

如果一种方法的 Behave 由一个或多个参数的值确定，则该方法通常更有用。我们可以使用方法参数将值传递给被调用的方法。请注意，参数名称必须彼此不同。

最简单的方法类型，其参数如下所示 -
```
def methodName(parameter1, parameter2, parameter3) { 
   // Method code goes here 
}
```

以下是带参数的简单方法的示例
```
class Example {
   static void sum(int a,int b) {
      int c = a+b;
      println(c);
   }  

   static void main(String[] args) {
      sum(10,5);
   } 
}
```

在此示例中，我们创建一个带有 2 个参数 `a` 和 `b` 的 `sum` 方法。两个参数都是 `int` 类型。然后，我们从 `main` 方法中调用 `sum` 方法，并将值传递给变量 `a` 和 `b`。

上述方法的输出将为值 15。

### 默认参数

Groovy 中还提供了为方法内的参数指定默认值的规定。如果没有将参数值传递给方法，则使用默认值。如果同时使用非默认参数和默认参数，则必须注意默认参数应定义在参数列表的末尾。

以下是带有参数的简单方法的示例 -
```
def someMethod(parameter1, parameter2 = 0, parameter3 = 0) { 
   // Method code goes here 
} 
```

让我们看一下之前看过的两个数字相加的相同示例，并创建一个具有一个默认参数和另一个非默认参数的方法 -
```
class Example { 
   static void sum(int a,int b = 5) { 
      int c = a+b; 
      println(c); 
   } 

   static void main(String[] args) {
      sum(6); 
   } 
}
```

在此示例中，我们创建一个带有两个参数 `a` 和 `b` 的 `sum` 方法。这两个参数都是 `int` 类型。此示例与上一示例之间的区别在于，在本例中，我们将 `b` 的默认值指定为 5。因此，当我们从 `main` 方法中调用 `sum` 方法时，我们可以选择仅传递一个值 6 和这将被分配给 `sum` 方法中的参数 `a`。

上述方法的输出将为值 11。

```
class Example {
   static void sum(int a,int b = 5) {
      int c = a+b;
      println(c);
   } 

   static void main(String[] args) {
      sum(6,6);
   } 
}
```

我们还可以通过传递 2 个值来调用 `sum` 方法，在上面的示例中，我们传递 2 个值 6。第二个值 6 实际上将替换分配给参数 `b` 的默认值。

上述方法的输出将为值 12。

### 方法返回值

方法还可以将值返回给调用程序。这在现代编程语言中是必需的，其中方法执行某种计算，然后将所需的值返回给调用方法。

以下是具有返回值的简单方法的示例。
```
class Example {
   static int sum(int a,int b = 5) {
      int c = a+b;
      return c;
   } 

   static void main(String[] args) {
      println(sum(6));
   } 
}
```

在上面的示例中，请注意，这次我们为方法 `sum` 指定了 `int` 类型的返回类型。在该方法中，我们使用 `return` 语句将总和值发送到调用主程序。由于该方法的值现在可用于 `main` 方法，因此我们使用 `println` 函数在控制台中显示该值。

上述方法的输出将为值 11。

## 实例方法

方法通常在 Groovy 的类内部实现，就像 Java 语言一样。类只不过是用于创建定义其属性和行为的不同对象的蓝图或模板。类对象表现出其类定义的属性和行为。因此，行为是通过在类内部创建方法来定义的。

我们将在后面的章节中更详细地了解类，但以下是类中方法实现的示例。在前面的示例中，我们将方法定义为静态方法，这意味着我们可以直接从类访问这些方法。方法的下一个示例是实例方法，其中通过创建类的对象来访问这些方法。我们将在后面的章节中再次看到类，现在我们将演示如何使用方法。

以下是如何实现方法的示例。

```groovy
class Example { 
   int x; 

   public int getX() { 
      return x; 
   } 

   public void setX(int pX) { 
      x = pX; 
   } 

   static void main(String[] args) { 
      Example ex = new Example(); 
      ex.setX(100); 
      println(ex.getX()); 
   } 
}
```

在上面的示例中，请注意，这次我们没有为类方法指定静态属性。在我们的 `main` 函数中，我们实际上创建了一个 `Example` 类的实例，然后调用 `ex` 对象的方法。

上述方法的输出将为值 `100`。

## 本地和外部参数名称

Groovy 提供了像 java 一样的功能来拥有本地和全局参数。在下面的示例中，`lx` 是一个局部参数，其作用域仅在 `getX()` 函数内，而 `x` 是一个全局属性，可以在整个示例类中访问。如果我们尝试在 `getX()` 函数之外访问变量 `lx`，我们将收到错误。

[现场演示](http://tpcg.io/iWjJ2h)

```groovy
class Example { 
   static int x = 100; 

   public static int getX() { 
      int lx = 200; 
      println(lx); 
      return x; 
   } 

   static void main(String[] args) { 
      println(getX()); 
   }  
}
```

当我们运行上面的程序时，我们将得到以下结果。

```
200
100
```

## 此方法用于属性

就像在 Java 中一样，groovy 可以使用 `this` 关键字访问其实例成员。下面的示例展示了当我们使用 `this.x` 语句时，它如何引用其实例并相应地设置 `x` 的值。

```groovy
class Example { 
   int x = 100; 

   public int getX() { 
      this.x = 200; 
      return x; 
   } 

   static void main(String[] args) {
      Example ex = new Example(); 
      println(ex.getX());
   }
}
```

当我们运行上面的程序时，我们会在控制台上打印出 `200` 的结果。

## Groovy - 文件 I/O

Groovy 在使用 I/O 时提供了许多辅助方法。Groovy 提供了更简单的类来为文件提供以下功能。

*   读取文件
*   写入文件
*   遍历文件树
*   读取数据对象并将其写入文件

除此之外，您始终可以使用下面列出的普通 Java 类进行文件 I/O 操作。

*   `java.io.File`
*   `java.io.InputStream`
*   `java.io.OutputStream`
*   `java.io.Reader`
*   `java.io.Writer`

### 读取文件

以下示例将输出 Groovy 中文本文件的所有行。Groovy 的 `File` 类中内置了 `eachLine` 方法，目的是确保读取文本文件的每一行。

```groovy
import java.io.File 
class Example { 
   static void main(String[] args) { 
      new File("E:/Example.txt").eachLine {  
         line -> println "line : $line"; 
      } 
   } 
}
```

`File` 类用于实例化一个新对象，该对象以文件名作为参数。然后它获取 `eachLine` 的函数，将其放入名为 `line` 的变量中并相应地打印它。

如果文件包含以下行，则会打印它们。

```
line : Example1
line : Example2
```

### 将文件内容作为整个字符串读取

如果您想以字符串形式获取文件的全部内容，可以使用文件类的 `text` 属性。以下示例展示了如何完成此操作。

```groovy
class Example { 
   static void main(String[] args) { 
      File file = new File("E:/Example.txt") 
      println file.text 
   } 
}
```

如果文件包含以下行，则会打印它们。

```
line : Example1 
line : Example2
```

### 写入文件

如果要写入文件，则需要使用 `writer` 类将文本输出到文件。以下示例展示了如何完成此操作。

```groovy
import java.io.File 
class Example { 
   static void main(String[] args) { 
      new File('E:/','Example.txt').withWriter('utf-8') { 
         writer -> writer.writeLine 'Hello World' 
      }  
   } 
}
```

如果打开文件 `Example.txt`，您将看到文件中打印出“Hello World”字样。

### 获取文件的大小

如果要获取文件的大小，可以使用文件类的 `length` 属性来获取文件的大小。以下示例展示了如何完成此操作。

```groovy
class Example {
   static void main(String[] args) {
      File file = new File("E:/Example.txt")
      println "The file ${file.absolutePath} has ${file.length()} bytes"
   } 
}
```

上面的代码将显示文件的大小（以字节为单位）。

### 测试文件是否是目录

如果要查看路径是文件还是目录，可以使用 `File` 类的 `isFile` 和 `isDirectory` 选项。以下示例展示了如何完成此操作。

```groovy
class Example { 
   static void main(String[] args) { 
      def file = new File('E:/') 
      println "File? ${file.isFile()}" 
      println "Directory? ${file.isDirectory()}" 
   } 
}
```

上面的代码将显示以下输出 -

```
File? false 
Directory? True
```

### 创建目录

如果要创建新目录，可以使用 `File` 类的 `mkdir` 函数。以下示例展示了如何完成此操作。

```groovy
class Example {
   static void main(String[] args) {
      def file = new File('E:/Directory')
      file.mkdir()
   } 
}
```

如果目录 `E:\Directory` 不存在，则会创建该目录。

### 删除文件

如果要删除文件，可以使用 `File` 类的 `delete` 函数。以下示例展示了如何完成此操作。

```groovy
class Example {
   static void main(String[] args) {
      def file = new File('E:/Example.txt')
      file.delete()
   } 
}
```

如果该文件存在，则将其删除。

### 复制文件

Groovy 还提供将一个文件的内容复制到另一个文件的功能。以下示例展示了如何完成此操作。

```groovy
class Example {
   static void main(String[] args) {
      def src = new File("E:/Example.txt")
      def dst = new File("E:/Example1.txt")
      dst << src.text
   } 
}
```

将创建文件 `Example1.txt`，并将文件 `Example.txt` 的所有内容复制到该文件。

### 获取目录内容

Groovy 还提供了列出驱动器和驱动器中的文件的功能。

以下示例显示如何使用 `File` 类的 `listRoots` 函数显示计算机上的驱动器。

```groovy
class Example { 
   static void main(String[] args) { 
      def rootFiles = new File("test").listRoots() 
      rootFiles.each { 
         file -> println file.absolutePath 
      }
   }
}
```

根据机器上可用的驱动器，输出可能会有所不同。在标准机器上，输出将类似于以下内容 -

```
C:\ 
D:\
```

以下示例演示如何使用 `File` 类的 `eachFile` 函数列出特定目录中的文件。

```groovy
class Example {
   static void main(String[] args) {
      new File("E:/Temp").eachFile() {  
         file->println file.getAbsolutePath()
      }
   } 
}
```

输出将显示目录 `E:\Temp` 中的所有文件。

如果要递归显示目录及其子目录中的所有文件，则可以使用 `File` 类的 `eachFileRecurse` 函数。以下示例展示了如何完成此操作。

```groovy
class Example { 
   static void main(String[] args) {
      new File("E:/temp").eachFileRecurse() {
         file -> println file.getAbsolutePath()
      }
   }
}
```

输出将显示目录 `E:\Temp` 及其子目录中的所有文件（如果存在）。

## Groovy - 可选

Groovy 是一种“可选”类型的语言，在理解该语言的基础知识时，这种区别非常重要。与 Java 相比，Java 是一种“强”类型语言，编译器知道每个变量的所有类型，并且可以在编译时理解和遵守契约。这意味着可以在编译时确定方法调用。

在 Groovy 中编写代码时，开发人员可以灵活地提供或不提供类型。这可以在实现上提供一些简单性，并且如果使用得当，可以以健壮和动态的方式为您的应用程序提供服务。

在 Groovy 中，可选类型是通过 `def` 关键字完成的。以下是 `def` 方法的用法示例-

[现场演示](http://tpcg.io/5BmZfv)

```groovy
class Example { 
   static void main(String[] args) { 
      // Example of an Integer using def 
      def a = 100; 
      println(a); 

      // Example of an float using def 
      def b = 100.10; 
      println(b); 

      // Example of an Double using def 
      def c = 100.101; 
      println(c);

      // Example of an String using def 
      def d = "HelloWorld"; 
      println(d); 
   } 
}
```

从上面的程序中，我们可以看到，我们没有将各个变量声明为 `Integer`、`float`、`double` 或 `string`，即使它们包含这些类型的值。

当我们运行上面的程序时，我们将得到以下结果 -

```
100
100.10
100.101
HelloWorld
```

可选类型在开发过程中可能是一个强大的实用程序，但在开发的后期阶段，当代码变得过于庞大和复杂时，可能会导致可维护性问题。

为了掌握如何在 Groovy 中使用可选类型而不让代码库陷入难以维护的混乱，最好在应用程序中采用“鸭子类型”的理念。

如果我们使用鸭子类型重写上面的代码，它看起来会像下面给出的那样。变量名称的命名通常与其所代表的类型相似，这使得代码更易于理解。

```groovy
class Example { 
   static void main(String[] args) { 
      // Example of an Integer using def 
      def aint = 100; 
      println(aint); 

      // Example of an float using def 
      def bfloat = 100.10; 
      println(bfloat); 

      // Example of an Double using def 
      def cDouble = 100.101; 
      println(cDouble);

      // Example of an String using def 
      def dString = "HelloWorld"; 
      println(dString); 
   } 
}
```

## Groovy - 数字

在 Groovy 中，数字实际上表示为对象，它们都是 `Integer` 类的实例。为了让一个对象做某事，我们需要调用其类中声明的方法之一。

Groovy 支持整数和浮点数。

*   整数是不包含分数的值。
*   浮点数是包含小数部分的十进制值。

Groovy 中的数字示例如下所示 -

```groovy
Integer x = 5; 
Float y = 1.25;
```

其中 `x` 是整数类型，`y` 是浮点数。

groovy中之所以将数字定义为对象，一般是因为有对数字进行操作的需求。在原始类型上提供类的概念称为包装类。

默认情况下，Groovy 中提供了以下包装类。

![包装类](img/ef44d928fb0454d819d21e27e82d29a7.png)

包装类的对象包含或包装其各自的原始数据类型。将原始数据类型转换为对象的过程称为装箱，这是由编译器负责的。将对象转换回其相应原始类型的过程称为拆箱。

### 例子

以下是装箱和拆箱的示例 -

```groovy
class Example { 
   static void main(String[] args) {
      Integer x = 5,y = 10,z = 0; 

      // The the values of 5,10 and 0 are boxed into Integer types 
      // The values of x and y are unboxed and the addition is performed 
      z = x+y; 
      println(z);
   }
}
```

上述程序的输出为 `15`。在上述示例中，值 `5`、`10` 和 `0` 首先相应地装箱到整数变量 `x`、`y` 和 `z` 中。然后，当执行 `x` 和 `y` 的加法时，这些值将从其 `Integer` 类型中拆箱。

## 数字方法

由于 Groovy 中的数字表示为类，因此以下是可用方法的列表。

| 编号 | 方法与说明 |
| --- | --- |
| 1 | [`xxx值()`](/groovy/groovy_xxxvalue.htm) 此方法采用 `Number` 作为参数，并根据调用的方法返回一个基本类型。 |
| 2 | [`相比于（）`](/groovy/groovy_compareto.htm) `CompareTo` 方法用于将一个数字与另一个数字进行比较。如果您想比较数字的值，这很有用。 |
| 3 | [`等于（）`](/groovy/groovy_equals.htm) 该方法确定调用该方法的 `Number` 对象是否等于作为参数传递的对象。 |
| 4 | [`的价值（）`](/groovy/groovy_valueof.htm) `valueOf` 方法返回保存传递的参数值的相关 `Number` 对象。 |
| 5 | [`toString()`](/groovy/groovy_tostring.htm) 该方法用于获取表示 `Number` 对象的值的 `String` 对象。 |
| 6 | [`解析Int()`](/groovy/groovy_parseint.htm) 该方法用于获取某个`String`的原始数据类型。`parseXxx()` 是一种静态方法，可以有一个或两个参数。 |
| 7 | [`绝对值()`](/groovy/groovy_abs.htm) 该方法给出参数的绝对值。参数可以是 `int`、`float`、`long`、`double`、`short`、`byte`。 |
| 8 | [`天花板（）`](/groovy/groovy_ceil.htm) `ceil` 方法给出大于或等于参数的最小整数。 |
| 9 | [`地面（）`](/groovy/groovy_floor.htm) 方法 `Floor` 给出小于或等于参数的最大整数。 |
| 10 | [`林特（）`](/groovy/groovy_rint.htm) `rint` 方法返回值最接近参数的整数。 |
| 11 | [`圆形的（）`](/groovy/groovy_round.htm) `round` 方法返回最接近的 `long` 或 `int`，如方法返回类型所给定。 |
| 12 | [`分钟（）`](/groovy/groovy_min.htm) 该方法给出两个参数中较小的一个。参数可以是 `int`、`float`、`long`、`double`。 |
| 13 | [`最大限度（）`](/groovy/groovy_max.htm) 该方法给出两个参数中的最大值。参数可以是 `int`、`float`、`long`、`double`。 |
| 14 | [`指数（）`](/groovy/groovy_exp.htm) 该方法返回自然对数 `e` 的底数，即参数的幂。 |
| 15 | [`日志（）`](/groovy/groovy_log.htm) 该方法返回参数的自然对数。 |
| 16 | [`战俘（）`](/groovy/groovy_pow.htm) 该方法返回第一个参数的第二个参数次方的值。 |
| 17 | [`开方（）`](/groovy/groovy_sqrt.htm) 该方法返回参数的平方根。 |
| 18 | [`罪（）`](/groovy/groovy_sin.htm) 该方法返回指定双精度值的正弦值。 |
| 19 | [`余弦()`](/groovy/groovy_cos.htm) 该方法返回指定双精度值的余弦值。 |
| 20 | [`正切（）`](/groovy/groovy_tan.htm) 该方法返回指定双精度值的正切。 |
| 21 | [`阿辛（）`](/groovy/groovy_asin.htm) 该方法返回指定双精度值的反正弦。 |
| 22 | [`acos()`](/groovy/groovy_acos.htm) 该方法返回指定双精度值的反余弦。 |
| 23 | [`晒黑（）`](/groovy/groovy_atan.htm) 该方法返回指定双精度值的反正切值。 |
| 24 | [`阿坦2()`](/groovy/groovy_atan2.htm) 该方法将直角坐标 `(x, y)` 转换为极坐标 `(r, theta)` 并返回 `theta`。 |
| 25 | [`到度()`](/groovy/groovy_numbers_todegrees.htm) 该方法将参数值转换为度数。 |
| 26 | [`弧度（）`](/groovy/groovy_radian.htm) 该方法将参数值转换为弧度。 |
| 27 | [`随机的（）`](/groovy/groovy_random.htm) 该方法用于生成 `0.0` 到 `1.0` 之间的随机数。范围为：`0.0 =< Math.random < 1.0`。不同的范围可以通过使用算术来实现。 |

# Groovy - 字符串

在 Groovy 中，字符串文字是通过将字符串文本括在引号中来构造的。

Groovy 提供了多种表示字符串文字的方法。Groovy 中的字符串可以用单引号 (`'`)、双引号 (`“`) 或三引号 (`“”"`) 括起来。此外，用三引号括起来的 Groovy 字符串可以跨越多行。

以下是 Groovy 中字符串的使用示例 -

[`现场演示`](http://tpcg.io/LOkkzU)

```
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

[`现场演示`](http://tpcg.io/Y0Okru)

```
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
| 1 | [两个字符串的连接](/groovy/groovy_concatenation_of_two_strings.htm) 字符串的连接可以通过简单的 `“+”` 运算符来完成。 |
| 2 | [字符串重复](/groovy/groovy_string_repetition.htm) 字符串的重复可以通过简单的 `“*”` 运算符来完成。 |
| 3 | [字符串长度](/groovy/groovy_string_length.htm) 字符串的长度由字符串的`length()`方法确定。 |

## 字符串方法

以下是 `String` 类支持的方法列表。

| 编号 | 方法与说明 |
| --- | --- |
| 1 | [`中心（）`](/groovy/groovy_center.htm) 返回一个长度为 `numberOfChars` 的新字符串，由左侧和右侧填充空格字符的接收者组成。 |
| 2 | [`比较忽略大小写()`](/groovy/groovy_comparetoignorecase.htm) 按字典顺序比较两个字符串，忽略大小写差异。 |
| 3 | [`连接（）`](/groovy/groovy_concat.htm) 将指定的字符串连接到该字符串的末尾。 |
| 4 | [`每个匹配()`](/groovy/groovy_eachmatch.htm) 处理给定字符串的每个正则表达式组（请参阅下一节）匹配的子字符串。 |
| 5 | [`以。。结束（）`](/groovy/groovy_endswith.htm) 测试该字符串是否以指定后缀结尾。 |
| 6 | [`equalsIgnoreCase()`](/groovy/groovy_equalsignorecase.htm) 将此字符串与另一个字符串进行比较，忽略大小写。 |
| 7 | [`获取()`](/groovy/groovy_getat.htm) 它返回索引位置处的字符串值 |
| 8 | [`指数（）`](/groovy/groovy_indexof.htm) 返回此字符串中指定子字符串第一次出现的索引。 |
| 9 | [`火柴（）`](/groovy/groovy_matches.htm) 它输出字符串是否与给定的正则表达式匹配。 |
| 10 | [`减（）`](/groovy/groovy_minus.htm) 删除字符串的值部分。 |
| 11 | [`下一个（）`](/groovy/groovy_next.htm) 该方法由 `String` 类的 `++` 运算符调用。它增加给定字符串中的最后一个字符。 |
| 12 | [`padLeft()`](/groovy/groovy_padleft.htm) 用左侧附加的空格填充字符串。 |
| 13 | [`padRight()`](/groovy/groovy_padright.htm) 用右侧附加的空格填充字符串。 |
| 14 | [`加（）`](/groovy/groovy_plus.htm) 追加一个字符串 |
| 15 | [`以前的（）`](/groovy/groovy_previous.htm) 此方法由 `CharSequence` 的 `--` 运算符调用。 |
| 16 | [`全部替换（）`](/groovy/groovy_replaceall.htm) 用该文本的闭包结果替换所有出现的捕获组。 |
| 17 | [`撤销（）`](/groovy/groovy_strings_reverse.htm) 创建一个与该字符串相反的新字符串。 |
| 18 | [`分裂（）`](/groovy/groovy_split.htm) 围绕给定正则表达式的匹配项拆分此字符串。 |
| 19 | [`子字符串()`](/groovy/groovy_substring.htm) 返回一个新字符串，它是此字符串的子字符串。 |
| 20 | [`toUpperCase()`](/groovy/groovy_touppercase.htm) 将此字符串中的所有字符转换为大写。 |
| 21 | [`toLowerCase()`](/groovy/groovy_tolowercase.htm) 将此字符串中的所有字符转换为小写。 |

# Groovy - 朗***************