# 欣快感 - 环境

* * *

本章介绍了 Euphoria 在各种平台上的安装。您可以按照以下步骤在 Linux、FreeBSD 和 32 位 Windows 上安装 Euphoria。因此，您可以根据您的工作环境选择步骤。

## Linux，免费 BSD 安装

官方网站提供了**.tar.gz**文件来在 Linux 或 BSD 操作系统上安装 Euphoria。您可以从其官方网站下载最新版本的 Euphoria -[下载 Euphoria](http://www.rapideuphoria.com/)。

获得 .tar.gz 文件后，执行以下三个简单步骤即可在 Linux 或 Free BSD 计算机上安装 Euphoria -

**步骤 1** - 安装文件

将下载的文件**euphoria-4.0b2.tar.gz**解压到要安装 Euphoria 的目录中。如果您想将其安装在 /home 目录中，如下所示：

```
$cp euphoria-4.0b2.tar.gz /home
$cd /home
$gunzip euphoria-4.0b2.tar.gz
$tar -xvf euphoria-4.0b2.tar

```

**这将在/home/euphoria-4.0b2**目录内创建一个目录层次结构，如下所示 -

```
$ls -l
-rw-r--r-- 1 1001 1001 2485 Aug 17 06:15 Jamfile
-rw-r--r-- 1 1001 1001 5172 Aug 20 12:37 Jamrules
-rw-r--r-- 1 1001 1001 1185 Aug 13 06:21 License.txt
drwxr-xr-x 2 1001 1001 4096 Aug 31 10:07 bin
drwxr-xr-x 7 1001 1001 4096 Aug 31 10:07 demo
-rw-r--r-- 1 1001 1001 366 Mar 18 09:02 file_id.diz
drwxr-xr-x 4 1001 1001 4096 Aug 31 10:07 include
-rw-r--r-- 1 1001 1001 1161 Mar 18 09:02 installu.doc
drwxr-xr-x 4 1001 1001 4096 Aug 31 10:07 source
drwxr-xr-x 19 1001 1001 4096 Sep 7 12:09 tests
drwxr-xr-x 2 1001 1001 4096 Aug 31 10:07 tutorial

```

**注意**- 文件名 euphoria-4.0b2.tar.gz 取决于可用的最新版本。我们在本教程中使用该语言的 4.0b2 版本。

**第 2 步**- 设置路径

安装 Euphoria 后，您需要设置正确的路径，以便 shell 可以找到所需的 Euphoria 二进制文件和实用程序。在继续之前，您需要设置以下三个重要的环境变量 -

*   将 PATH 环境变量设置为指向 /home/euphoria-4.0b2/bin 目录。

*   将 EUDIR 环境变量设置为指向 /home/euphoria-4.0b2。

*   将 EUINC 环境变量设置为指向 /home/euphoria-4.0b2/include。

这些变量可以设置如下 -

```
$export PATH=$PATH:/home/euphoria-4.0b2/bin
$export EUDIR=/home/euphoria-4.0b2
$export EUINC=/home/euphoria-4.0b2/include

```

**注意**- 上述用于设置环境变量的命令可能会有所不同，具体取决于您的 Shell。我们使用*bash* shell 执行这些命令来设置变量。

**步骤 3** - 确认安装

确认Euphoria是否安装成功。

执行以下命令 -

```
$eui -version

```

如果得到如下结果，则说明Euphoria安装成功；否则你必须返回并再次检查所有步骤。

```
$eui -version
Euphoria Interpreter 4.0.0 beta 2 (r2670) for Linux
Using System Memory
$

```

就这样，Euphoria 编程环境已在您的 UNIX 计算机上准备就绪，您可以通过简单的步骤开始编写复杂的程序。

## WIN32和DOS安装

官方网站提供了**.exe**文件来在 WIN32 或 DOS 操作系统上安装 Euphoria。您可以从其官方网站下载最新版本的 Euphoria -[下载 Euphoria](http://www.rapideuphoria.com/)。

获得 .exe 文件后，请遵循以下三个简单步骤，在 WIN32 或 DOS 计算机上安装 Euphoria 编程语言 -

**步骤 1** - 安装文件

双击下载的**.exe**安装程序以安装所有文件。我们下载了 euphoria-40b2.exe 文件进行安装。

文件名 euphoria-40b2.exe 取决于可用的最新版本。我们使用该语言的版本 4 beta 2。

默认情况下，Euphoria 将安装在 C:\ *euphoria-40b2*目录中，但您也可以选择所需的位置。

**步骤 2** - 重新启动机器

重新启动机器以完成安装。

**步骤 3** - 确认安装

确认Euphoria是否安装成功。

执行以下命令 -

```
c:\>eui -version

```

如果得到如下结果，则说明Euphoria安装成功；否则你必须返回并再次检查所有步骤。

```
c:\>eui -version
Euphoria Interpreter 4.0.0 beta 2 (r2670) for Windows
Using Managed Memory

c:\>

```

就这样，Euphoria 编程环境已经在您的 WIN32 机器上准备好了，您可以通过简单的步骤开始编写复杂的程序。

## 欣快感翻译员

根据您使用的平台，Euphoria 有多个解释器 -

*   主要解释器是**eui**。

*   在 Windows 平台上，您有两种选择。如果运行**eui**，则会创建一个控制台窗口。如果运行**euiw**，则不会创建控制台，使其适合 GUI 应用程序。

*   Euphoria 并不关心您选择的文件扩展名。然而按照惯例；基于控制台的应用程序带有**.ex**扩展名。

*   基于 GUI 的应用程序具有**.exw**扩展名，包含文件具有**.e**扩展名。