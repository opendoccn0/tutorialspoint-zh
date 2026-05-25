# Pycharm - 了解基础知识

* * *

本章将讨论 PyCharm 的基础知识，让您轻松地开始在 PyCharm 编辑器中工作。

当您第一次启动 PyCharm 时，您可以看到一个欢迎屏幕，其中包含 IDE 的入口点，例如 -

*   创建或打开项目
*   从版本控制中检查项目
*   查看文档
*   配置IDE

![Pycharm 基础知识](img/d66fff687bfee0b3466d04f6084fdce9.png)

回想一下，在上一章中，我们创建了一个名为**demo1**的项目，并且在本教程中我们将引用同一个项目。现在我们将开始在同一项目中创建新文件以了解 PyCharm Editor 的基础知识。

![演示项目](img/380927e1ec533b0e50293d8e59b866de.png)

上面的快照描述了 demo1 的项目概述以及创建新文件的选项。**让我们创建一个名为main.py**的新文件。

main.py 中包含的代码如下 -

```
y = 3

def print_stuff():
   print ("Calling print_stuff")
   print (y)
   z = 4
   print (z)
   print("exiting print_stuff")

print_stuff() # we call print_stuff and the program execution goes to (***)
print(y) # works fine
print (z) # NameError!!!

```

**使用 PyCharm Editor 在文件main.py**中创建的代码显示如下 -

![主要工程](img/410775449747aa72c15a1426ec156eb1.png)

该代码可以在IDE环境中运行。下面讨论运行程序的基本演示 -

![运行主程序](img/41b602ce3ea6218c04706db838b73e68.png)

请注意，我们在指定的代码中包含了一些错误，以便控制台可以按照预期的方式执行代码并显示输出。

![显示输出](img/f88715ae7850523ac7c73fdc533657f9.png)