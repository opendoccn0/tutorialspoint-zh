# C++环境设置

## 本地环境设置

如果您仍然愿意为 C++ 设置环境，则您的计算机上需要安装以下两个软件。

### 文本编辑器

这将用于输入您的程序。少数编辑器的示例包括 Windows 记事本、操作系统编辑命令、Brief、Epsilon、EMACS 和 vim 或 vi。

文本编辑器的名称和版本可能因不同操作系统而异。例如，记事本将在 Windows 上使用，vim 或 vi 可以在 Windows 以及 Linux 或 UNIX 上使用。

您使用编辑器创建的文件称为源文件，对于 C++，它们通常以扩展名`.cpp`、`.cp`或`.c`命名。

应该有一个文本编辑器来开始您的 C++ 编程。

### C++编译器

这是一个实际的 C++ 编译器，它将用于将源代码编译为最终的可执行程序。

大多数 C++ 编译器并不关心您为源代码提供的扩展名，但如果您不另外指定，许多编译器将默认使用`.cpp`。

最常用且免费的编译器是 GNU C/C++ 编译器，否则，如果您有相应的操作系统，则可以使用 HP 或 Solaris 的编译器。

## 安装 GNU C/C++ 编译器

### UNIX/Linux 安装

如果您使用的是`Linux 或 UNIX`，则通过从命令行输入以下命令来检查您的系统上是否安装了 GCC -

```
$ g++ -v
```

如果您已经安装了 GCC，那么它应该打印一条消息，如下所示 -

```
Using built-in specs.
Target: i386-redhat-linux
Configured with: ../configure --prefix=/usr .......
Thread model: posix
gcc version 4.1.2 20080704 (Red Hat 4.1.2-46)
```

如果未安装 GCC，则您必须使用[https://gcc.gnu.org/install/上提供的详细说明自行安装它](https://gcc.gnu.org/install/)

### Mac OS X 安装

如果您使用 Mac OS X，获取 GCC 的最简单方法是从 Apple 网站下载 Xcode 开发环境并按照简单的安装说明进行操作。

Xcode 目前可在[developer.apple.com/technologies/tools/](https://developer.apple.com/technologies/tools/)上获取。

### Windows 安装

要在 Windows 上安装 GCC，您需要安装 MinGW。要安装 MinGW，请访问 MinGW 主页[www.mingw.org](http://www.mingw.org)，然后点击链接进入 MinGW 下载页面。下载最新版本的 MinGW 安装程序，其名称应为`MinGW-<version>.exe`。

安装 MinGW 时，您至少必须安装`gcc-core`、`gcc-g++`、`binutils`和 MinGW 运行时，但您可能希望安装更多。

将 MinGW 安装的 bin 子目录添加到`PATH`环境变量中，以便您可以在命令行上通过简单名称指定这些工具。

安装完成后，您将能够从 Windows 命令行运行`gcc`、`g++`、`ar`、`ranlib`、`dlltool`和其他几个 GNU 工具。