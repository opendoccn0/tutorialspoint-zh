# Matplotlib - Jupyter 笔记本

## 简介

Jupyter 是一个松散的缩写词，意思是 Julia、Python 和 R。这些编程语言是 Jupyter 应用程序的第一个目标语言，但如今，笔记本技术还支持许多其他语言。

## IPython 的发展

2001 年，Fernando Pérez 开始开发 `IPython`。`IPython` 是一种用于多种编程语言的交互式计算的命令 shell，最初是为 Python 开发的。

考虑 `IPython` 提供的以下功能：

*   交互式 shell（终端和基于 Qt）。
*   基于浏览器的笔记本，支持代码、文本、数学表达式、内联图和其他媒体。
*   支持交互式数据可视化和 GUI 工具包的使用。
*   灵活的、可嵌入的解释器可以加载到自己的项目中。

2014 年，Fernando Pérez 宣布了一个 `IPython` 的衍生项目，名为 `Project Jupyter`。`IPython` 将继续作为 Python shell 和 Jupyter 内核存在，而 `IPython` 的笔记本和其他与语言无关的部分将转移到 `Jupyter` 名称下。`Jupyter` 添加了对 Julia、R、Haskell 和 Ruby 的支持。

## 启动 Jupyter Notebook

要启动 `Jupyter Notebook`，请打开 `Anaconda navigator`（`Anaconda` 中包含的桌面图形用户界面，允许您启动应用程序并轻松管理 `Conda` 包、环境和通道，而无需使用命令行命令）。

![蟒蛇导航器](img/2b26cddea8451fe3bc3c5ddc1a9dc106.png)

导航器显示发行版中已安装的组件。

![Anaconda 导航器根](img/7bd8339dd3b50e4933c586dd2cb847a5.png)

从导航器启动 `Jupyter Notebook`：

![Jupyter笔记本](img/e7ae5a88487aab5330dc3f170123fc36.png)

您将看到该应用程序在 Web 浏览器中打开，地址如下：`http://localhost:8888`。

![命令提示符](img/271e96621af6edc93385f9cbb20b93e5.png)

您可能想从制作一个新笔记本开始。您可以通过单击“文件选项卡”中的“新建按钮”轻松完成此操作。您会看到可以选择创建常规文本文件、文件夹和终端。最后，您还将看到制作 `Python 3` 笔记本的选项。

![Python 3 笔记本](img/3249a26206cfbbce610a1c3aa2562050.png)