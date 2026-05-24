# ES6 - 环境

* * *

本章我们将讨论ES6环境的搭建。

## 本地环境设置

JavaScript 可以在任何浏览器、任何主机和任何操作系统上运行。您将需要以下内容来编写和测试 JavaScript 程序标准 -

### 文本编辑器

文本编辑器可以帮助您编写源代码。少数编辑器的示例包括 Windows Notepad、Notepad++、Emacs、vim 或 vi 等。使用的编辑器可能因操作系统而异。源文件通常以**扩展名.js命名**

### 安装 Node.js

**Node.js**是一个用于服务器端 JavaScript 的开源、跨平台运行时环境。Node.js 需要在没有浏览器支持的情况下运行 JavaScript。它使用 Google V8 JavaScript 引擎来执行代码。您可以下载 Node.js 源代码或适合您平台的预构建安装程序。节点可在[https://nodejs.org/en/download获取](https://nodejs.org/en/download/)

## 在 Windows 上安装

下载并运行Node 的**.msi 安装程序**

![MSI 安装程序](img/4030bbbaf6b49d54546048442c2af869.png)

要验证安装是否成功，请在终端窗口中输入命令***node –v 。***

![节点-v](img/15f9e738d64189225c41693fac133f32.png)

## 在 Mac OS X 上安装

要在 OS X 上安装 node.js，您可以下载一个预编译的二进制包，这使得安装变得简单又方便。前往[www.nodejs.org](https://nodejs.org/en/)并单击安装按钮下载最新的软件包。

![最新套餐](img/cd6fb530f276bc961697dac1032cf6f7.png)

按照安装向导安装**.dmg**中的软件包，该向导将安装**node**和**npm**。npm 是 Node 包管理器，它有助于安装 Node.js 的附加包。

![安装节点](img/688539020f667a43926173b387ab56c2.png)

## 在 Linux 上安装

在安装 Node.js 和 npm 之前，您需要安装一些**依赖项。**

*   **Ruby**和**海湾合作委员会**。您需要 Ruby 1.8.6 或更高版本以及 GCC 4.2 或更高版本

*   **自制。**Homebrew 是一个最初用于 Mac 的包管理器，但它已被移植到 Linux 上，称为 Linuxbrew。您可以在[http://brew.sh/的](http://brew.sh/)[http://brew.sh/linuxbrew](http://brew.sh/linuxbrew)上了解有关 Homebrew 的更多信息。

## 集成开发环境 (IDE) 支持

JavaScript 可以构建在多种开发环境上，例如 Visual Studio、Sublime Text 2、WebStorm/PHPStorm、Eclipse、Brackets 等。本节讨论 Visual Studio Code 和 Brackets IDE。这里使用的开发环境是Visual Studio Code（Windows平台）。

## 视觉工作室代码

这是 Visual Studio 的开源 IDE。它适用于 Mac OS X、Linux 和 Windows 平台。VScode 可从[https://code.visualstudio.com](https://code.visualstudio.com/?utm_expid=101350005-31.YsqwCVJESWmc4UCMDLsNRw.0)获取。

### 在 Windows 上安装

下载适用于 Windows 的 Visual Studio Code。

![适用于 Windows 的 Visual Studio 代码](img/64c59ba1eec45471c46388e96bb2e2c4.png)

双击 VSCodeSetup.exe![VSCode设置](img/50add4a43df8a4675059ddfce2f8b730.png)以启动安装过程。这只需要一分钟。

![设置向导](img/458223cedfcd9f7da22d96aea6b8920e.png)

以下是 IDE 的屏幕截图。

![IDE截图](img/dc0b76720d1fda4b8ba1233b3f0beab6.png)

您可以通过右键单击文件 → 在命令提示符中打开来直接遍历到文件的路径。同样，“**在资源管理器中显示**”选项会在文件资源管理器中显示文件。

![在资源管理器中显示](img/7d53685ea733bf162da0e5dd3b772527.png)

### 在 Mac OS X 上安装

[Visual Studio Code 的 Mac OS X 特定安装指南可在https://code.visualstudio.com/docs/setup/setup-overview](https://code.visualstudio.com/docs/setup/setup-overview)找到

### 在 Linux 上安装

Visual Studio Code 的 Linux 特定安装指南可在 https://code.visualstudio.com/Docs/editor/setup 找到[。](https://code.visualstudio.com/docs/setup/setup-overview)

## 括号

Brackets 是一款用于 Web 开发的免费开源编辑器，由 Adob​​e Systems 创建。它适用于 Linux、Windows 和 Mac OS X。Brackets 可从[http://brackets.io](http://brackets.io/)获取。

![括号](img/342e08fbf8e3c05c47186a5c8b5b79f8.png)

您可以通过添加一个扩展 Brackets Shell 在 Brackets 本身内运行 DOS 提示符/Shell。

![提示外壳](img/87a23d461d770ea6b1dd5b4905026f85.png)

安装后，您将在编辑器的右侧找到一个 shell 图标![编辑器图标](img/7537631138ac4c131f6849c0bc5788ab.png)。单击该图标后，您将看到 shell 窗口，如以下屏幕截图所示。

![壳](img/2ee78a3733254d43eaaa5fa9a2fa127c.png)

你都准备好了！！！