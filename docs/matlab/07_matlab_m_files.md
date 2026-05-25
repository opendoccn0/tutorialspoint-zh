# MATLAB - M 文件

* * *

到目前为止，我们已经使用了 MATLAB 环境作为计算器。然而，MATLAB 也是一种功能强大的编程语言，以及交互式计算环境。

在前面的章节中，您学习了如何从 MATLAB 命令提示符输入命令。MATLAB 还允许您将一系列命令写入文件并将该文件作为完整单元执行，就像编写函数并调用它一样。

## M档案

MATLAB 允许编写两种程序文件 -

*   **脚本**- 脚本文件是**扩展名为 .m**的程序文件。在这些文件中，您编写一系列要一起执行的命令。脚本不接受输入，也不返回任何输出。他们对工作区中的数据进行操作。

*   **函数**- 函数文件也是带有**.m 扩展名的**程序文件。函数可以接受输入并返回输出。内部变量是函数的局部变量。

您可以使用 MATLAB 编辑器或任何其他文本编辑器来创建**.m**文件。在本节中，我们将讨论脚本文件。脚本文件包含多行连续的 MATLAB 命令和函数调用。您可以通过在命令行中键入脚本名称来运行脚本。

## 创建并运行脚本文件

要创建脚本文件，您需要使用文本编辑器。您可以通过两种方式打开 MATLAB 编辑器 -

*   使用命令提示符
*   使用IDE

如果您使用命令提示符，请在命令提示符中键入**edit 。**这将打开编辑器。您可以直接输入**edit**，然后输入文件名（扩展名为 .m）

```
edit 
Or
edit <filename>

```

上面的命令将在默认的 MATLAB 目录中创建该文件。如果您想将所有程序文件存储在特定文件夹中，则必须提供完整路径。

让我们创建一个名为 progs 的文件夹。在命令提示符 (>>) 处键入以下命令 -

```
mkdir progs    % create directory progs under default directory
chdir progs    % changing the current directory to progs
edit  prog1.m  % creating an m file named prog1.m

```

如果您是第一次创建该文件，MATLAB 会提示您确认。单击“是”。

![创建脚本文件](img/fcb675eba475faf632c60d58332d14ce.png)

或者，如果您使用 IDE，请选择“新建”->“脚本”。这也会打开编辑器并创建一个名为 Untitled.txt 的文件。您可以在键入代码后命名并保存文件。

在编辑器中输入以下代码 -

[*现场演示*](http://tpcg.io/WUpirG) *```
NoOfStudents = 6000;
TeachingStaff = 150;
NonTeachingStaff = 20;

Total = NoOfStudents + TeachingStaff ...
   + NonTeachingStaff;
disp(Total);

```

创建并保存文件后，您可以通过两种方式运行它 -

*   单击编辑器窗口上的**“运行”按钮或**

*   只需在命令提示符中输入文件名（不带扩展名）： >> prog1

命令窗口提示符显示结果 -

```
6170

```

### 例子

创建一个脚本文件，然后键入以下代码 -

[*现场演示*](http://tpcg.io/9URaSz) *```
a = 5; b = 7;
c = a + b
d = c + sin(b)
e = 5 * d
f = exp(-d)

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
c =  12
d =  12.657
e =  63.285
f =    3.1852e-06

```**