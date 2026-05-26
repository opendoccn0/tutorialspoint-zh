# Python-网络环境

***

Python 3 可用于 Windows、Mac OS 和大多数 Linux 操作系统。尽管 Python 2 可用于许多其他操作系统，但对它们的 Python 3 支持要么尚未提供，要么已被放弃。

## 本地环境设置

打开终端窗口并输入`python`以查明它是否已安装以及安装的版本。

## 获取Python

### Windows平台

最新版本的 Python 3 (Python 3.5.1) 的二进制文件可在[此下载页面上找到](https://www.python.org/downloads/windows/)

可以使用以下不同的安装选项。

*   Windows x86-64 可嵌入 zip 文件
*   Windows x86-64 可执行安装程序
*   Windows x86-64 基于 Web 的安装程序
*   Windows x86 可嵌入 zip 文件
*   Windows x86 可执行安装程序
*   Windows x86 基于 Web 的安装程序

**注意**- 为了安装 Python 3.5.1，最低操作系统要求是带有 SP1 的 Windows 7。对于版本 3.0 至 3.4.x，Windows XP 是可接受的。

### Linux平台

不同版本的 Linux 使用不同的包管理器来安装新包。

在 Ubuntu Linux 上，使用以下终端命令安装 Python 3。

```
$sudo apt-get install python3-minimal
```

从源安装

从 Python 的下载 URL 下载 Gzip 源 tarball - [https://www.python.org/ftp/python/3.5.1/Python-3.5.1.tgz](https://www.python.org/ftp/python/3.5.1/Python-3.5.1.tgz)

```
Extract the tarball
tar xvfz Python-3.5.1.tgz
Configure and Install:
cd Python-3.5.1
./configure --prefix = /opt/python3.5.1
make  
sudo make install
```

### MacOS

从此 URL 下载 Mac OS 安装程序 - [https://www.python.org/downloads/mac-osx/](https://www.python.org/downloads/mac-osx/)

*   Mac OS X 64 位/32 位安装程序 - `python-3.5.1-macosx10.6.pkg`
*   Mac OS X 32 位 i386/PPC 安装程序 - `python-3.5.1-macosx10.5.pkg`

双击该包文件并按照向导说明进行安装。

最新的源代码、二进制文件、文档、新闻等可在 Python 官方网站上找到 -

**Python 官方网站**- [https://www.python.org/](https://www.python.org/)

您可以从以下站点下载 Python 文档。该文档有 HTML、PDF 和 PostScript 格式。

**Python 文档网站**- [www.python.org/doc/](https://www.python.org/doc/)

## 设置路径

程序和其他可执行文件可以位于许多目录中。因此，操作系统提供了一个搜索路径，列出了它搜索可执行文件的目录。

重要的特点是 -

*   该路径存储在环境变量中，该变量是由操作系统维护的命名字符串。该变量包含命令 shell 和其他程序可用的信息。

*   路径变量在 Unix 中命名为`PATH`，在 Windows 中命名为`Path`（Unix 区分大小写；Windows 不区分大小写）。

*   在 Mac OS 中，安装程序处理路径详细信息。要从任何特定目录调用 Python 解释器，您必须将 Python 目录添加到您的路径中。

## 在 Unix/Linux 下设置路径

将 Python 目录添加到 Unix 中特定会话的路径 -

*   **在 csh shell 中**- 输入 `setenv PATH "$PATH:/usr/local/bin/python3"` 并按 Enter。

*   **在 bash shell (Linux) 中**- 输入 `export PYTHONPATH=/usr/local/bin/python3.4` 并按 Enter。

*   **在 sh 或 ksh shell 中**- 输入 `PATH="$PATH:/usr/local/bin/python3"` 并按 Enter。

**注意 -** `/usr/local/bin/python3` 是 Python 目录的路径。

## 在 Windows 下设置路径

将 Python 目录添加到 Windows 中特定会话的路径 -

*   **在命令提示符处**- 输入 `path %path%;C:\Python` 并按 Enter。

**注意**- `C:\Python` 是 Python 目录的路径

## 运行Python

有三种不同的方式来启动 Python -

### 互动口译员

您可以从 Unix、DOS 或任何其他为您提供命令行解释器或 shell 窗口的系统启动 Python。

命令行输入`python`。

立即在交互式解释器中开始编码。

```
$python             # Unix/Linux

or 

python%             # Unix/Linux

or 

C:>python           # Windows/DOS
```

### 集成开发环境

如果您的系统上有支持 Python 的 GUI 应用程序，您也可以从图形用户界面 (GUI) 环境运行 Python。

*   **Unix** - IDLE 是第一个用于 Python 的 Unix IDE。

*   **Windows** - `PythonWin`是第一个 Python 的 Windows 界面，是一个带有 GUI 的 IDE。

*   **Macintosh** - Macintosh 版本的 Python 以及 IDLE IDE 可从主网站获取，可作为 MacBinary 或 BinHex 文件下载。

如果您无法正确设置环境，那么您可以寻求系统管理员的帮助。确保 Python 环境已正确设置并且工作正常。

**注意**- 后续章节中给出的所有示例均使用 Windows 7 和 Ubuntu Linux 上可用的 Python 3.4.1 版本执行。

我们已经在线搭建了Python编程环境，以便您在学习理论的同时可以在线执行所有可用的示例。请随意修改任何示例并在线执行。