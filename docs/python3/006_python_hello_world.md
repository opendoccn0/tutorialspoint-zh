# Python——Hello World 程序

* * *

## 在 Python 中打印你好，世界

本教程将教您如何使用 Python 编程语言编写简单的**Hello World**程序。该程序将使用Python内置的print()函数来打印字符串Hello, world! 在我们的屏幕上。

**Hello World**程序是用通用编程语言编写的基本计算机代码，用作测试程序。它不要求任何输入，并在输出控制台上显示**Hello World消息。**用于测试编译和运行程序所需的软件是否已正确安装。

## 命令提示符下的 Hello World 程序

使用 Python 解释器显示**Hello World**消息非常容易。从 Windows 操作系统的命令终端启动 Python 解释器，并从 Python 提示符发出**打印语句，如下所示 -**

```
PS C:\> python
Python 3.11.2 (tags/v3.11.2:878ead1, Feb 7 2023, 16:38:35) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.

>>> print ("Hello World")
Hello World

```

同样，Linux 系统上打印 Hello World 消息。

```
$ python3
Python 3.10.6 (main, Mar 10 2023, 10:55:28) [GCC 11.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.

>>> print ("Hello World")
Hello World

```

## 使用脚本的 Hello World 程序

Python 解释器也可以在脚本模式下工作。打开任意文本编辑器，输入以下文本并另存为 Hello.py

```
print ("Hello World")

```

对于 Windows 操作系统，打开命令提示符终端 (CMD) 并运行程序，如下所示 -

```
C:\>python hello.py

```

这将显示以下输出

```
你好世界

```

从 Linux 终端运行程序

```
$ python3 hello.py

```

这将显示以下输出

```
你好世界

```

## 使用 Shebang #! 在 Linux 脚本中

在Linux中，您可以将Python程序转换为自可执行脚本。代码中的第一条语句应该是 shebang **#!** 。它必须包含 Python 可执行文件的路径。在Linux中，Python安装在/usr/bin目录中，可执行文件的名称是python3。因此，我们将此语句添加到 hello.py 文件中

```
#!/usr/bin/python3

print ("Hello World")

```

您还需要使用 chmod +x 命令授予文件可执行权限

```
$ chmod +x hello.py

```

然后，您可以使用以下命令行运行该程序 -

```
$ ./hello.py

```

这将显示以下输出

```
你好世界

```

这样，我们就可以使用解释器模式和脚本模式在Python中编写并运行**Hello World程序。**