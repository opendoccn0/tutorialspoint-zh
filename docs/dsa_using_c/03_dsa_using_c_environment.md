# 使用 C 的 DSA - 环境设置

* * *

## 本地环境设置

如果您仍然愿意设置 C 编程语言环境，则您的计算机上需要有以下两个软件：(a) 文本编辑器和 (b) C 编译器。

## 文本编辑器

这将用于输入您的程序。少数编辑器的示例包括 Windows 记事本、操作系统编辑命令、Brief、Epsilon、EMACS 和 vim 或 vi。

文本编辑器的名称和版本可能因不同操作系统而异。例如，记事本将在 Windows 上使用，vim 或 vi 可以在 Windows 上使用，也可以在 Linux 或 UNIX 上使用。

您使用编辑器创建的文件称为源文件，包含程序源代码。**C 程序的源文件通常以扩展名“ .c** ”命名。

在开始编程之前，请确保您有一个文本编辑器，并且您有足够的经验来编写计算机程序、将其保存在文件中、编译并最终执行它。

## C 编译器

源文件中编写的源代码是程序的人类可读源。它需要被“编译”，变成机器语言，这样你的CPU才能真正按照给定的指令执行程序。

该 C 编程语言编译器将用于将您的源代码编译为最终的可执行程序。我假设您具有有关编程语言编译器的基本知识。

最常用且免费的编译器是 GNU C/C++ 编译器，否则，如果您有各自的操作系统，则可以使用 HP 或 Solaris 的编译器。

以下部分将指导您如何在各种操作系统上安装 GNU C/C++ 编译器。我将 C/C++ 一起提及是因为 GNU gcc 编译器适用于 C 和 C++ 编程语言。

## 在 UNIX/Linux 上安装

如果您使用的是**Linux 或 UNIX**，请通过从命令行输入以下命令来检查您的系统上是否安装了 GCC -

```
$ gcc -v

```

如果你的机器上安装了 GNU 编译器，那么它应该打印一条消息，如下所示 -

```
Using built-in specs.
Target: i386-redhat-linux
Configured with: ../configure --prefix=/usr .......
Thread model: posix
gcc version 4.1.2 20080704 (Red Hat 4.1.2-46)

```

如果未安装 GCC，则您必须使用[https://gcc.gnu.org/install/上提供的详细说明自行安装它](https://gcc.gnu.org/install/)

本教程是基于 Linux 编写的，所有给出的示例都是在 Linux 系统的 Cent OS 版本上编译的。

## Mac 操作系统上的安装

如果您使用 Mac OS X，获取 GCC 的最简单方法是从 Apple 网站下载 Xcode 开发环境并按照简单的安装说明进行操作。设置 Xcode 后，您将能够使用 C/C++ 的 GNU 编译器。

Xcode 目前可在[developer.apple.com/technologies/tools/](https://developer.apple.com/technologies/tools/)上获取。

## 在 Windows 上安装

要在 Windows 上安装 GCC，您需要安装 MinGW。要安装 MinGW，请访问 MinGW 主页[www.mingw.org](https://www.mingw.org)，然后点击链接进入 MinGW 下载页面。下载最新版本的 MinGW 安装程序，该程序应命名为 MinGW-<version>.exe。

安装 MinWG 时，您至少必须安装 gcc-core、gcc-g++、binutils 和 MinGW 运行时，但您可能希望安装更多。

将 MinGW 安装的 bin 子目录添加到**PATH**环境变量中，以便您可以在命令行上通过简单名称指定这些工具。

安装完成后，您将能够从 Windows 命令行运行 gcc、g++、ar、ranlib、dlltool 和其他几个 GNU 工具。