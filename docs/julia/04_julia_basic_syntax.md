# Julia 编程 - 基本语法

* * *

最简单的第一个 Julia 程序（以及许多其他编程语言）是打印**hello world**。脚本如下 -

![你好世界](img/52f49561147b274545f6083632cac7bc.png)

如果您已将 Julia 添加到路径中，则可以将相同的脚本保存在文件***hello.jl中，并可以通过在命令提示符下键入 Julia*** ***hello.jl***来运行。或者，也可以通过键入***include(“hello.jl”)***从 Julia REPL 运行相同的内容。该命令将计算所有有效表达式并返回最后的输出。

## 变量

计算机程序最简单的定义是什么？最简单的可能是计算机程序是对各种数据执行的一系列指令。

这里的数据可以是人名、地点、人的门牌号，甚至是你所做的事情的列表。在计算机编程中，当我们需要标记这些信息时，我们给它一个名称（比如A）并称之为***变量***。从这个意义上说，我们可以说变量是一个包含数据的盒子。

让我们看看如何将数据分配给变量。非常简单，只需输入即可。例如，

```
student_name = “Ram”
roll_no = 15
marks_math = 9.5

```

这里，第一个变量即**student_name**包含一个**字符串**，第二个变量即**roll_no**包含一个**数字**，第三个变量即**marks_math**包含一个**浮点数**。我们看到，与其他编程语言如C++、Python等不同，在Julia中我们不必指定变量的类型，因为它可以推断等号右侧对象的类型。

### 文体约定和允许的变量名称

以下是变量名称的一些约定 -

*   Julia 中变量的名称区分大小写。因此，变量**Student_name**和**Student_name**不会相同。

*   Julia 中的变量名称应始终以字母开头，之后我们可以使用数字、字母、下划线等任何内容。

*   在 Julia 中，通常使用小写字母，多个单词之间用下划线分隔。

*   我们应该为变量使用清晰、简短、切中要点的名称。

*   一些有效的 Julia 变量名称包括**Student_name、roll_no、speed、current_time**。

## 评论

在 Julia 中编写注释与 Python 非常相似。根据用法，注释有两种类型 -

### 单行评论

在 Julia 中，单行注释以 # **（井号标签）**符号开头，一直持续到该行的末尾。假设如果您的注释超过一行，那么您也应该在下一行添加 # 符号并可以继续注释。下面给出的是显示单行注释的代码片段 -

**例子**

```
julia> #This is an example to demonstrate the single lined comments.
julia> #Print the given name

```

### 多行注释

在 Julia 中，多行注释是一段文本，就像单行注释一样，但它在注释的开头用分隔符 #= 括起来，在注释的末尾用分隔符 =# 括起来。下面给出的是显示多行注释的代码片段 -

**例子**

```
julia> #= This is an example to demonstrate the multi-line comments that tells us about tutorialspoint.com. At this website you can browse the best resource for Online Education.=#
julia> print(www.tutorialspoint.com)

```