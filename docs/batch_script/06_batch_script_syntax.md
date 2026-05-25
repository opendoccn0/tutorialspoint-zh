# 批处理脚本 - 语法

* * *

通常，批处理文件中的第一行通常包含以下命令。

## 回声命令

```
@echo off

```

默认情况下，批处理文件将在运行时显示其命令。第一个命令的目的是关闭该显示。命令“echo off”关闭整个脚本的显示，“echo off”命令本身除外。前面的“at”符号“@”使该命令也适用于其自身。

## 文档

批处理文件通常还包含以“Rem”命令开头的行。这是输入注释和文档的一种方式。计算机会忽略 Rem 之后的行中的任何内容。对于复杂性不断增加的批处理文件，添加注释通常是一个好主意。

## 第一批脚本程序

让我们构建简单的第一个批处理脚本程序。打开记事本并输入以下代码行。将文件另存为“List.cmd”。

该代码执行以下操作 -

*   使用 echo off 命令确保在执行代码时不显示命令。

*   Rem 命令用于添加注释来说明该批处理文件到底做了什么。

*   dir 命令用于获取位置 C:\Program Files 的内容。

*   “>”命令用于将输出重定向到文件 C:\lists.txt。

*   最后用echo命令告诉用户操作完成。

```
@echo off 
Rem This is for listing down all the files in the directory Program files 
dir "C:\Program Files" > C:\lists.txt 
echo "The program has completed"

```

执行上述命令时，C:\Program Files 中的文件名将被发送到文件 C:\Lists.txt，并在命令提示符中显示“程序已完成”消息。