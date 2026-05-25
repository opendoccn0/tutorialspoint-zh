# LISP - 环境设置

* * *

## 本地环境设置

如果您仍然愿意为 Lisp 编程语言设置环境，则您的计算机上需要有以下两个软件：(a) 文本编辑器和 (b) Lisp 执行器。

## 文本编辑器

这将用于输入您的程序。少数编辑器的示例包括 Windows 记事本、操作系统编辑命令、Brief、Epsilon、EMACS 和 vim 或 vi。

文本编辑器的名称和版本可能因不同操作系统而异。例如，记事本将在 Windows 上使用，vim 或 vi 可以在 Windows 上使用，也可以在 Linux 或 UNIX 上使用。

您使用编辑器创建的文件称为源文件，包含程序源代码。**Lisp 程序的源文件通常以扩展名“ .lisp** ”命名。

在开始编程之前，请确保您有一个文本编辑器，并且您有足够的经验来编写计算机程序，将其保存在文件中，最后执行它。

## Lisp 执行器

源文件中编写的源代码是程序的人类可读源。它需要被“执行”，转变成机器语言，这样你的CPU才能真正按照给定的指令执行程序。

这种 Lisp 编程语言将用于将源代码执Behave最终的可执行程序。我假设您有编程语言的基本知识。

CLISP 是 GNU Common LISP 多架构编译器，用于在 Windows 中设置 LISP。windows版本在windows下使用MingW模拟unix环境。安装程序会处理此问题并自动将 clisp 添加到 Windows PATH 变量中。

您可以从此处获取适用于 Windows 的最新 CLISP - [https://sourceforge.net/projects/clisp/files/latest/download](https://sourceforge.net/projects/clisp/files/latest/download)

![列表环境设置](img/5b2bf4821c7083c4c34909572707945d.png)

默认情况下，它在“开始”菜单中为逐行解释器创建一个快捷方式。

## 如何使用 CLISP

在安装过程中，如果您选择选项（推荐）， **clisp**会自动添加到您的 PATH 变量中。这意味着您只需打开一个新的命令提示符窗口并输入“clisp”即可启动编译器。

要运行 *.lisp 或 *.lsp 文件，只需使用 -

```
clisp hello.lisp

```