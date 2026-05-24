# JDB - 语法

* * *

本章介绍 JDB 命令的语法。该语法包含四个部分，如下所示：

*   JDB
*   选项
*   班级
*   论点

## 句法

JDB的语法如下。

```
jdb [ options ] [ class ] [ arguments ]

```

## JDB

它从 Java 开发工具包调用 jdb.exe。

## 选项

其中包括用于高效调试 Java 程序的命令行选项。JDB 启动器接受所有选项（例如 -D、-classpath 和 -X）以及一些其他高级选项，例如（-attach、-listen、-launch 等）。

## 班级

它是您要对其执行调试操作的类名。

## 论点

这些是在运行时给予程序的输入值。例如，arg[0]、arg[1] 到 main() 方法。

在上述四个环节中，期权是最重要的环节。