# Tcl - 数据类型

* * *

Tcl 的原始数据类型是字符串，我们经常可以在 Tcl 上找到仅字符串语言的引号。这些原始数据类型依次为列表和关联数组创建复合数据类型。在Tcl中，数据类型不仅可以表示简单的Tcl对象，还可以表示复杂的对象，例如句柄、图形对象（主要是部件）和I/O通道。让我们研究一下上述各项的详细信息。

## 简单的 Tcl 对象

在Tcl中，无论是整数、布尔值、浮点数还是字符串。当你想使用一个变量时，可以直接给它赋值，没有Tcl中声明的步骤。这些不同类型的对象可以有内部表示。它可以在需要时将一种数据类型转换为另一种数据类型。为变量赋值的语法如下 -

[*现场演示*](http://tpcg.io/OT81Mm) *```
#!/usr/bin/tclsh

set myVariable 18
puts $myVariable

```

执行上述代码时，会产生以下结果 -

```
18

```

上面的语句将创建一个变量名称 myVariable 并将其存储为字符串，尽管我们没有使用双引号。现在，如果我们尝试对变量进行算术运算，它会自动转换为整数。一个简单的例子如下所示 -

[*现场演示*](http://tpcg.io/6acTDs) *```
#!/usr/bin/tclsh

set myVariable 18
puts [expr $myVariable + 6 + 9]

```

执行上述代码时，会产生以下结果 -

```
33

```

需要注意的一件重要事情是，这些变量没有任何默认值，必须在使用之前为其赋值。

如果我们尝试使用 put 进行打印，该数字将转换为正确的字符串。与其他语言相比，Tcl 具有内部和外部两种表示形式，有助于轻松创建复杂的数据结构。此外，Tcl 由于其动态对象特性而更加高效。

## 字符串表示

与其他语言不同，在 Tcl 中，当它只是一个单词时，不需要包含双引号。一个例子可以是 -

[*现场演示*](http://tpcg.io/ojC8cD) *```
#!/usr/bin/tclsh

set myVariable hello
puts $myVariable

```

执行上述代码时，会产生以下结果 -

```
hello

```

当我们想要表示多个字符串时，可以使用双引号或大括号。如下所示 -

[*现场演示*](http://tpcg.io/Ay1Mq8) *```
#!/usr/bin/tclsh

set myVariable "hello world"
puts $myVariable
set myVariable {hello world}
puts $myVariable

```

执行上述代码时，会产生以下结果 -

```
hello world
hello world

```

## 列表

列表只不过是一组元素。使用双引号或大括号的一组单词可用于表示简单列表。一个简单的列表如下所示 -

[*现场演示*](http://tpcg.io/tPAoDC) *```
#!/usr/bin/tclsh

set myVariable {red green blue}
puts [lindex $myVariable 2]
set myVariable "red green blue"
puts [lindex $myVariable 1]

```

执行上述代码时，会产生以下结果 -

```
blue
green

```

## 关联数组

关联数组的索引（键）不一定是整数。它通常是一个类似于键值对的字符串。一个简单的例子如下所示 -

[*现场演示*](http://tpcg.io/x8oK5P) *```
#!/usr/bin/tclsh

set  marks(english) 80
puts $marks(english)
set  marks(mathematics) 90
puts $marks(mathematics)

```

执行上述代码时，会产生以下结果 -

```
80
90

```

## 手柄

Tcl 句柄通常用于表示文件和图形对象。这些可以包括网络请求的句柄以及其他通道，如串行端口通信、套接字或 I/O 设备。以下是创建文件句柄的示例。

```
set myfile [open "filename" r]

```

[您将在Tcl 文件 I/O](/tcl-tk/tcl_file_io.htm)章节中看到有关文件的更多详细信息。******