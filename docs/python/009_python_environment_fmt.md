# Python-环境设置

学习 Python 之旅的第一步是将其安装到您的计算机上。如今，大多数计算机，尤其是 Linux 操作系统，都预装了 Python。但是，它可能不是最新版本。

Python 可在多种平台上使用，包括 Linux 和 Mac OS X。让我们了解如何设置 Python 环境。

*   Unix（Solaris、Linux、FreeBSD、AIX、HP/UX、SunOS、IRIX 等）
*   赢得 9x/NT/2000
*   Macintosh（英特尔、PPC、68K）
*   操作系统/2
*   DOS（多个版本）
*   掌上操作系统
*   诺基亚手机
*   WindowsCE
*   橡子/RISC操作系统
*   贝奥斯
*   阿米加
*   虚拟管理系统/开放虚拟管理系统
*   QNX
*   VxWorks
*   心灵术士

Python 还被移植到 Java 和 .NET 虚拟机

## 本地环境设置

打开终端窗口并输入`python`以查明它是否已安装以及安装的版本。如果 Python 已经安装，那么您将收到类似如下的消息：

```
$ python
Python 3.11.2 (main, Feb 8 2023, 14:49:24) [GCC 9.4.0] on linux
Type "help", "copyright", "credits" or "license" for more information.

>>>

```

## 获取并安装 Python

最新的、最新的源代码、二进制文件、文档、新闻等，可以在Python的官方网站[https://www.python.org/上找到](https://www.python.org/)

您可以从[https://www.python.org/doc/](https://www.python.org/doc/)下载 Python 文档。该文档以 HTML、PDF 和 PostScript 格式提供。

Python 发行版可用于多种平台。您只需下载适用于您的平台的二进制代码并安装 Python。

如果您的平台的二进制代码不可用，您需要 C 编译器来手动编译源代码。编译源代码在选择安装中所需的功能方面提供了更大的灵活性。

以下是在各种平台上安装 Python 的快速概述 -

## 在 Ubuntu Linux 上安装 Python

要检查 Python 是否已安装，请打开 Linux 终端并输入以下命令 -

```
$ python3.11 --version

```

在 Ubuntu Linux 中，安装 Python 最简单的方法是使用`apt`。始终建议更新所有已配置存储库中的包列表。

```
$ sudo apt update

```

即使更新后，最新版本的 Python 也可能无法安装，具体取决于您使用的 Ubuntu 版本。为了解决这个问题，请添加`deadsnakes`存储库。

```
$ sudo apt-get install software-properties-common
$ sudo add-apt-repository ppa:deadsnakes/ppa

```

再次更新包列表。

```
$ sudo apt update

```

要安装最新的 Python 3.11 版本，请在终端中输入以下命令 -

```
$ sudo apt-get install python3.11

```

检查是否已正确安装。

```
$ python3
Python 3.11.2 (main, Feb 8 2023, 14:49:24) [GCC 9.4.0] on linux
Type "help", "copyright", "credits" or "license" for more information.

>>> print ("Hello World")
Hello World

>>>

```

## 在其他 Linux 上安装 Python

以下是在 Unix/Linux 机器上安装 Python 的简单步骤。

*   打开 Web 浏览器并转到[https://www.python.org/downloads/](https://www.python.org/downloads/)。

*   点击链接下载适用于 Unix/Linux 的压缩源代码。

*   下载并解压文件。

*   如果您想自定义某些选项，请编辑`Modules/Setup`文件。

现在发出以下命令：

```
$ run ./configure script
$ make
$ make install

```

这会将 Python 安装在标准位置`/usr/local/bin`并将其库安装在`/usr/local/lib/pythonXX`处，其中 XX 是 Python 的版本。

### 使用 Yum 命令

Red Hat Enterprise Linux (RHEL 8) 默认情况下不安装 Python 3。我们通常在 CentOS 和其他相关变体上使用`yum`命令。在RHEL 8上安装Python-3的过程如下：

```
$ sudo yum install python3

```

## 在 Windows 上安装 Python

需要注意的是，Python 3.10 及以上版本无法安装在 Windows 7 或更早版本的操作系统上。

安装Python的推荐方法是使用官方安装程序。主页本身提供了最新稳定版本的链接。您还可以在[https://www.python.org/downloads/windows/ 上找到它。](https://www.python.org/downloads/windows/)

您可以找到适用于 32 位和 64 位架构的嵌入式软件包和安装程序。

![可嵌入的包](img/74f9bb48cdb5950620131c394ce3bf41.png)

让我们下载 64 位 Windows 安装程序 -

（[https://www.python.org/ftp/python/3.11.2/python-3.11.2-amd64.exe](https://www.python.org/ftp/python/3.11.2/python-3.11.2-amd64.exe)）

双击已下载的文件开始安装。

![图片-9.jpg](img/8c8ef60c50a05e9807e89bb100c42ef5.png)

虽然您可以通过单击“立即安装”按钮立即继续，但建议选择路径相对较短的安装文件夹，并勾选第二个复选框以更新`PATH`变量。

接受此安装向导中其余步骤的默认值以完成安装。

![图 10](img/ac86026ebb84aea04ac2300c432f2421.png)

打开Window命令提示符终端并运行`python`来检查安装是否成功。

```
C:\Users\Acer>python
Python 3.11.2 (tags/v3.11.2:878ead1, Feb 7 2023, 16:38:35) [MSC v.1934
64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>>

```

Python 的标准库有一个名为`IDLE`的可执行模块——`Integrated Development and Learning Environment`的缩写。从 Window 开始菜单找到它并启动。

![闲置的](img/c515de3be2c97539a511909b30dca0d0.png)

`IDLE`包含 Python shell（交互式解释器）和一个可自定义的多窗口文本编辑器，具有语法突出显示、智能缩进、自动完成等功能。它是跨平台的，因此在 Windows、MacOS 和 Linux 上的工作方式相同。它还具有一个调试器，可以设置断点、单步执行以及查看全局和本地名称空间。

以下是在 Windows 计算机上安装 Python 的步骤。

*   打开 Web 浏览器并转到[https://www.python.org/downloads/](https://www.python.org/downloads/)。

*   单击 Windows 安装程序`python-XYZ.msi`文件的链接，其中 XYZ 是您需要安装的版本。

*   要使用此安装程序`python-XYZ.msi`，Windows 系统必须支持 Microsoft Installer 2.0。将安装程序文件保存到本地计算机，然后运行它以查明您的计算机是否支持 MSI。

*   运行下载的文件。这会弹出 Python 安装向导，非常易于使用。只需接受默认设置，等待安装完成即可。

### Macintosh 安装

最近的 Mac 都安装了 Python，但它可能已经过时了几年。有关获取当前版本以及支持 Mac 上开发的额外工具的说明，请参阅[http://www.python.org/download/mac/ 。](https://www.python.org/download/mac/)对于 Mac OS X 10.3（2003 年发布）之前的旧版 Mac 操作系统，可以使用 MacPython。

Jack Jansen 维护它，您可以在他的网站上完全访问整个文档 - [http://www.cwi.nl/~jack/macpython.html](http://www.cwi.nl/~jack/macpython.html)。您可以找到 Mac OS 安装的完整安装详细信息。

## 设置路径

程序和其他可执行文件可以位于许多目录中，因此操作系统提供了一个搜索路径，其中列出了操作系统搜索可执行文件的目录。

该路径存储在环境变量中，该变量是由操作系统维护的命名字符串。该变量包含命令 shell 和其他程序可用的信息。

路径变量在 Unix 中命名为`PATH`，在 Windows 中命名为`Path`（Unix 区分大小写；Windows 不区分大小写）。

在 Mac OS 中，安装程序处理路径详细信息。要从任何特定目录调用 Python 解释器，您必须将 Python 目录添加到您的路径中。

## 在 Unix/Linux 下设置路径

将 Python 目录添加到 Unix 中特定会话的路径 -

*   **在 csh shell 中**- 输入`setenv PATH "$PATH:/usr/local/bin/python"`并按 Enter。

*   **在 bash shell (Linux) 中**- 输入`export PATH="$PATH:/usr/local/bin/python"`并按 Enter。

*   **在 sh 或 ksh shell 中**- 输入`PATH="$PATH:/usr/local/bin/python"`并按 Enter。

*   **注意**- `/usr/local/bin/python`是 Python 目录的路径

## 在 Windows 下设置路径

将 Python 目录添加到 Windows 中特定会话的路径 -

**在命令提示符处**- 输入`path %path%;C:\Python`并按 Enter。

**注意**- `C:\Python`是 Python 目录的路径

## Python环境变量

以下是 Python 可以识别的重要环境变量 -

| 先生。 | 变量和描述 |
| --- | --- |
| 1 | `PYTHONPATH` 它的作用与`PATH`类似。该变量告诉 Python 解释器在哪里找到导入到程序中的模块文件。它应该包括Python源库目录和包含Python源代码的目录。`PYTHONPATH` 有时由 Python 安装程序预设。 |
| 2 | `PYTHONSTARTUP` 它包含包含Python源代码的初始化文件的路径。每次启动解释器时都会执行它。它在 Unix 中名为 `.pythonrc.py`，包含加载实用程序或修改 `PYTHONPATH` 的命令。 |
| 3 | `PYTHONCASEOK` 它在 Windows 中用于指示 Python 在 import 语句中查找第一个不区分大小写的匹配项。将此变量设置为任意值以激活它。 |
| 4 | `PYTHONHOME` 它是一个替代模块搜索路径。它通常嵌入在 `PYTHONSTARTUP` 或 `PYTHONPATH` 目录中，以便于切换模块库。 |

## 运行Python

有三种不同的方式来启动 Python -

### 互动口译员

您可以从 Unix、DOS 或任何其他为您提供命令行解释器或 shell 窗口的系统启动 Python。

命令行输入`python`。

立即在交互式解释器中开始编码。

```
$python # Unix/Linux
or
python% # Unix/Linux
or
C:> python # Windows/DOS

```

以下是所有可用命令行选项的列表 -

| 先生。 | 选项和说明 |
| --- | --- |
| 1 | `-d` 它提供调试输出。 |
| 2 | `-O` 它生成优化的字节码（生成 `.pyo` 文件）。 |
| 3 | `-S` 不要在启动时运行 `import site` 来查找 Python 路径。 |
| 4 | `-v` 详细输出（导入语句的详细跟踪）。 |
| 5 | `-X` 禁用基于类的内置异常（只需使用字符串）；从版本 1.6 开始已过时。 |
| 6 | `-c command` 运行作为 `cmd` 字符串发送的 Python 脚本 |
| 7 | `file` 从给定文件运行 Python 脚本 |

### 来自命令行的脚本

可以通过在应用程序上调用解释器来在命令行执行 Python 脚本，如下所示 -

```
$python script.py # Unix/Linux

or

python% script.py # Unix/Linux

or

C: >python script.py # Windows/DOS

```

**注意**- 确保文件权限模式允许执行。

### 集成开发环境

如果您的系统上有支持 Python 的 GUI 应用程序，您也可以从图形用户界面 (GUI) 环境运行 Python。

*   **Unix** - `IDLE` 是第一个用于 Python 的 Unix IDE。

*   **Windows** - `PythonWin` 是第一个 Python 的 Windows 界面，是一个带有 GUI 的 IDE。

*   **Macintosh** - Macintosh 版本的 Python 以及 `IDLE` IDE 可从主网站获取，可作为 MacBinary 或 BinHex 文件下载。

如果您无法正确设置环境，那么您可以向系统管理员寻求帮助。确保 Python 环境已正确设置并且工作正常。

我们提供了**Python在线编译器/解释器**，可以帮助您直接从浏览器**编辑**和**执行**代码。尝试单击该图标![运行按钮](img/317f07410ea396a7bfe6f820f87f26cd.png)运行以下Python代码来打印常规的“Hello, World!”。

> 下面的代码框允许您更改代码的值。**尝试更改`print()`**中的值并再次运行以验证结果。

```
# This is my first Python program.
# This will print 'Hello, World!' as the output

print ("Hello, World!");

```