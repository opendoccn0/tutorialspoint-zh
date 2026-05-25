# AI 与 Python – 入门

在本章中，我们将学习如何开始使用Python。我们还将了解 Python 如何帮助人工智能。

## 为什么Python适合人工智能

人工智能被认为是未来的趋势技术。已经有许多应用程序对此进行了开发。因此，许多公司和研究人员对此产生了兴趣。但这里出现的主要问题是，这些人工智能应用程序可以用哪种编程语言来开发？有多种编程语言，如 Lisp、Prolog、C++、Java 和 Python，可用于开发人工智能应用程序。其中，Python编程语言非常受欢迎，原因如下：

### 简单的语法和更少的编码

与其他可用于开发人工智能应用程序的编程语言相比，Python 涉及的代码非常少，语法也很简单。由于这个特性，测试可以更容易，我们可以更专注于编程。

### AI 项目的内置库

使用 Python 进行 AI 的一个主要优势是它带有内置库。Python 拥有几乎所有类型的人工智能项目的库。例如，`NumPy`、`SciPy`、`matplotlib`、`nltk`、`SimpleAI` 是 Python 的一些重要的内置库。

*   **开源** - Python 是一种开源编程语言。这使得它在社会上广泛流行。
*   **可用于广泛的编程** - Python 可用于广泛的编程任务，例如小型 shell 脚本到企业 Web 应用程序。这是Python适合AI项目的另一个原因。

## Python的特点

Python 是一种高级、解释性、交互式、面向对象的脚本语言。Python 被设计为具有高度可读性。它经常使用英语关键字，而其他语言则使用标点符号，并且它的句法结构比其他语言更少。Python 的功能包括以下内容：

*   **易于学习** - Python 关键字很少、结构简单、语法定义明确。这使得学生能够快速掌握该语言。
*   **易于阅读** - Python 代码定义更清晰且肉眼可见。
*   **易于维护** - Python 的源代码相当易于维护。
*   **广泛的标准库** - Python 的大部分库在 UNIX、Windows 和 Macintosh 上非常可移植且跨平台兼容。
*   **交互模式** - Python 支持交互模式，允许对代码片段进行交互测试和调试。
*   **可移植** - Python 可以在各种硬件平台上运行，并且在所有平台上具有相同的接口。
*   **可扩展** - 我们可以向 Python 解释器添加低级模块。这些模块使程序员能够添加或自定义他们的工具以提高效率。
*   **数据库** - Python 提供所有主要商业数据库的接口。
*   **GUI 编程** - Python 支持 GUI 应用程序，可以创建这些应用程序并将其移植到许多系统调用、库和 Windows 系统，例如 Windows MFC、Macintosh 和 Unix 的 X Window 系统。
*   **可扩展** - Python 为大型程序提供了比 shell 脚本更好的结构和支持。

### Python 的重要特性

现在让我们考虑一下 Python 的以下重要特性：

*   它支持函数式和结构化编程方法以及 OOP。
*   它可以用作脚本语言，也可以编译为字节码以构建大型应用程序。
*   它提供非常高级的动态数据类型并支持动态类型检查。
*   它支持自动垃圾收集。
*   它可以轻松地与 C、C++、COM、ActiveX、CORBA 和 Java 集成。

## 安装Python

Python 发行版可用于大量平台。您只需下载适用于您的平台的二进制代码并安装 Python。

如果您的平台的二进制代码不可用，您需要 C 编译器来手动编译源代码。编译源代码在选择安装中所需的功能方面提供了更大的灵活性。

以下是在各种平台上安装 Python 的快速概述：

### Unix 和 Linux 安装

请按照以下步骤在 Unix/Linux 计算机上安装 Python。

1.  打开 Web 浏览器并访问 [https://www.python.org/downloads](https://www.python.org/downloads)
2.  点击链接下载适用于 Unix/Linux 的压缩源代码。
3.  下载并解压文件。
4.  如果您想自定义某些选项，请编辑 `Modules/Setup` 文件。
5.  运行 `./configure` 脚本。
6.  执行 `make`。
7.  执行 `make install`。

这会将 Python 安装在标准位置 `/usr/local/bin` 并将其库安装在 `/usr/local/lib/pythonXX` 处，其中 `XX` 是 Python 的版本。

### Windows安装

请按照以下步骤在 Windows 计算机上安装 Python。

1.  打开 Web 浏览器并访问 [https://www.python.org/downloads](https://www.python.org/downloads)
2.  单击 Windows 安装程序 `python-XYZ.msi` 文件的链接，其中 `XYZ` 是您需要安装的版本。
3.  要使用此安装程序 `python-XYZ.msi`，Windows 系统必须支持 Microsoft Installer 2.0。将安装程序文件保存到本地计算机，然后运行它以查明您的计算机是否支持 MSI。
4.  运行下载的文件。这会弹出 Python 安装向导，非常易于使用。只需接受默认设置并等待安装完成。

### Macintosh 安装

如果您使用的是 Mac OS X，建议您使用 Homebrew 安装 Python 3。它是 Mac OS X 的一个很棒的软件包安装程序，而且非常易于使用。如果您没有 Homebrew，可以使用以下命令安装它：

```bash
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

我们可以使用以下命令更新包管理器：

```bash
$ brew update
```

现在运行以下命令在您的系统上安装 Python3：

```bash
$ brew install python3
```

## 设置路径

程序和其他可执行文件可以位于许多目录中，因此操作系统提供了一个搜索路径，其中列出了操作系统搜索可执行文件的目录。

该路径存储在环境变量中，该变量是由操作系统维护的命名字符串。该变量包含命令 shell 和其他程序可用的信息。

路径变量在 Unix 中命名为 `PATH`，在 Windows 中命名为 `Path`（Unix 区分大小写；Windows 不区分大小写）。

在 Mac OS 中，安装程序处理路径详细信息。要从任何特定目录调用 Python 解释器，您必须将 Python 目录添加到您的路径中。

### 在 Unix/Linux 下设置路径

将 Python 目录添加到 Unix 中特定会话的路径：

*   在 `csh` shell 中，输入 `setenv PATH "$PATH:/usr/local/bin/python"` 并按 `Enter`。
*   在 `bash` shell 中 (Linux)，输入 `export PATH="$PATH:/usr/local/bin/python"` 并按 `Enter`。
*   在 `sh` 或 `ksh` shell 中，输入 `PATH="$PATH:/usr/local/bin/python"` 并按 `Enter`。

**注意** - `/usr/local/bin/python` 是 Python 目录的路径。

### 在 Windows 下设置路径

将 Python 目录添加到 Windows 中特定会话的路径：

*   **在命令提示符处** - 输入 `path %path%;C:\Python` 并按 `Enter`。

**注意** - `C:\Python` 是 Python 目录的路径。

## 运行Python

现在让我们看看运行 Python 的不同方法。方法如下所述：

### 互动口译员

我们可以从 Unix、DOS 或任何其他提供命令行解释器或 shell 窗口的系统启动 Python。

*   在命令行中输入 `python`。
*   立即在交互式解释器中开始编码。

```bash
$ python   # Unix/Linux
```

或者

```bash
python%   # Unix/Linux
```

或者

```bash
C:> python # Windows/DOS
```

以下是所有可用命令行选项的列表：

| 编号 | 选项和说明 |
| :--- | :--- |
| 1 | `-d` 它提供调试输出。 |
| 2 | `-o` 它生成优化的字节码（生成 `.pyo` 文件）。 |
| 3 | `-S` 不要在启动时运行 `import site` 来查找 Python 路径。 |
| 4 | `-v` 详细输出（导入语句的详细跟踪）。 |
| 5 | `-X` 禁用基于类的内置异常（仅使用字符串）；从版本 1.6 开始已过时。 |
| 6 | `-c command` 运行作为 `cmd` 字符串发送的 Python 脚本。 |
| 7 | `file` 从给定文件运行 Python 脚本。 |

### 来自命令行的脚本

可以通过调用应用程序上的解释器来在命令行执行 Python 脚本，如下所示：

```bash
$ python script.py   # Unix/Linux
```

或者，

```bash
python% script.py    # Unix/Linux
```

或者，

```bash
C:> python script.py # Windows/DOS
```

**注意** - 确保文件权限模式允许执行。

### 集成开发环境

如果您的系统上有支持 Python 的 GUI 应用程序，您也可以从图形用户界面 (GUI) 环境运行 Python。

*   **Unix** - `IDLE` 是第一个用于 Python 的 Unix IDE。
*   **Windows** - `PythonWin` 是第一个 Python 的 Windows 界面，是一个带有 GUI 的 IDE。
*   **Macintosh** - Macintosh 版本的 Python 以及 `IDLE` IDE 可从主网站获取，可作为 MacBinary 或 BinHex 文件下载。

如果您无法正确设置环境，那么您可以向系统管理员寻求帮助。确保 Python 环境已正确设置并且工作正常。

我们还可以使用另一个名为 `Anaconda` 的 Python 平台。它包括数百个流行的数据科学软件包以及适用于 Windows、Linux 和 MacOS 的 `conda` 软件包和虚拟环境管理器。您可以根据您的操作系统从链接 [https://www.anaconda.com/download/](https://www.anaconda.com/download/) 下载它。

在本教程中，我们使用 MS Windows 上的 Python 3.6.3 版本。