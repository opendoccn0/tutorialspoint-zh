# 批处理脚本 - 日志记录

* * *

可以使用重定向命令在批处理脚本中登录。

## 句法

```
test.bat > testlog.txt 2> testerrors.txt

```

## 例子

创建一个名为 test.bat 的文件并在该文件中输入以下命令。

```
net statistics /Server

```

上面的命令有错误，因为 net stats 命令的选项给出了错误的方式。

## 输出

如果带有上述 test.bat 文件的命令运Behave

```
test.bat > testlog.txt 2> testerrors.txt

```

然后您打开文件 testerrors.txt，您将看到以下错误。

```
The option /SERVER is unknown.

```

该命令的语法是 -

```
NET STATISTICS
[WORKSTATION | SERVER]

```

键入 NET HELPMSG 3506 可以获得更多帮助。

如果您打开名为 testlog.txt 的文件，它将显示执行了哪些命令的日志。

```
C:\tp>net statistics /Server

```