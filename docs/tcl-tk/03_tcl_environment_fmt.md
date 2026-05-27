# Tcl - 环境设置

* * *

## 本地环境设置

如果您愿意为 Tcl 设置环境，您的计算机上需要以下两个软件应用程序 -

*   文本编辑器
*   Tcl 解释器。

## 文本编辑器

这将用于输入您的程序。一些文本编辑器的示例包括 Windows 记事本、操作系统编辑命令、Brief、Epsilon、EMACS 和 vim 或 vi。

文本编辑器的名称和版本可能因不同操作系统而异。例如，记事本将在 Windows 上使用，vim 或 vi 可以在 Windows 上使用，也可以在 Linux 或 UNIX 上使用。

您使用文本编辑器创建的文件称为源文件，包含程序源代码。**Tcl 程序的源文件以扩展名`.tcl`命名。**

在开始编程之前，请确保您有一个文本编辑器，并且您有足够的经验来编写计算机程序、将其保存在文件中、构建它并最终执行它。

## Tcl 解释器

它只是一个小程序，使您能够键入 Tcl 命令并逐行执行它们。它会停止 `tcl` 文件的执行，以防遇到错误，这与完全执行的编译器不同。

让我们有一个 `helloWorld.tcl` 文件，如下所示。我们将使用它作为第一个程序，我们在您选择的平台上运行。

```
#!/usr/bin/tclsh

puts "Hello World!" 

```

## 在 Windows 上安装

从可用的 Active Tcl 二进制文件列表中下载最新版本的 Windows [安装程序。](https://www.activestate.com/activetcl/downloads)活跃的 Tcl 社区版免费供个人使用。

运行下载的可执行文件来安装 Tcl，可以按照屏幕上的说明进行操作。

现在，我们可以通过使用“cd”命令切换到包含该文件的文件夹来构建并运行 Tcl 文件（例如 `helloWorld.tcl`），然后使用以下步骤执行程序。

```
C:\Tcl> tclsh helloWorld.tcl

```

我们可以看到以下输出。

```
C:\Tcl> hello world

```

`C:\Tcl` 是我用来保存样本的文件夹。您可以将其更改为保存 Tcl 程序的文件夹。

## 在 Linux 上安装

大多数 Linux 操作系统都内置了 Tcl，您可以立即开始使用这些系统。如果它不可用，您可以使用以下命令下载并安装 Tcl-Tk。

```
$ yum install tcl tk

```

现在，我们可以通过使用“cd”命令切换到包含该文件的文件夹来构建并运行一个 Tcl 文件（例如 `helloWorld.tcl`），然后使用以下步骤执行该程序。

```
$ tclsh helloWorld.tcl

```

我们可以看到以下输出。

```
$ hello world

```

## 在基于 Debian 的系统上安装

如果您的操作系统中不可用，您可以使用以下命令下载并安装 Tcl-Tk。

```
$ sudo apt-get install tcl tk

```

现在，我们可以通过使用“cd”命令切换到包含该文件的文件夹来构建并运行一个 Tcl 文件（例如 `helloWorld.tcl`），然后使用以下步骤执行该程序。

```
$ tclsh helloWorld.tcl

```

我们可以看到以下输出。

```
$ hello world

```

## 在 Mac OS X 上安装

从可用的 Active Tcl 二进制文件列表中下载最新版本的 Mac OS X [软件包。](https://www.activestate.com/activetcl/downloads)活跃的 Tcl 社区版免费供个人使用。

运行下载的可执行文件来安装 Active Tcl，这可以按照屏幕上的说明进行操作。

现在，我们可以通过使用“cd”切换到包含该文件的文件夹来构建并运行一个 Tcl 文件（例如 `helloWorld.tcl`），然后使用以下步骤执行该程序。

```
$ tclsh helloWorld.tcl

```

我们可以看到以下输出。

```
$ hello world

```

## 从源文件安装

当二进制包不可用时，您可以使用从源文件安装的选项。通常首选在 Windows 和 Mac OS X 上使用 Tcl 二进制文件，因此下面仅显示基于 UNIX 的系统上的源代码编译。

*   下载[源文件。](https://www.tcl.tk/software/tcltk/download.html)

*   现在，切换到下载的文件夹后，使用以下命令进行提取、编译和构建。

```
$ tar zxf tcl8.6.1-src.tar.gz
$ cd tcl8.6.1
$ cd unix
$ ./configure —prefix=/opt —enable-gcc
$ make
$ sudo make install

```

**注意** - 确保将文件名更改为在上面给出的命令 1 和 2 中下载的版本。