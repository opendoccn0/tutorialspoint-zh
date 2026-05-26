# IPython - 安装

IPython 默认包含在 Python 的 Anaconda 发行版中。它可以从 Anaconda 的下载页面[www.anaconda.com/download/](https://www.anaconda.com/download/)下载。此链接提供了适用于所有主要操作系统（Windows、MacOS 和 Linux）和架构（32 位和 64 位）的二进制文件。

要在标准 Python 安装中单独安装 IPython，您可以使用 `pip` 命令，如下所示：

```
pip3 install ipython
```

IPython 内部使用以下包：

| 序号 | IPython 依赖项和功能 |
| :--- | :--- |
| 1 | `色拉马` 用于从 Python 打印彩色终端文本的跨平台 API |
| 2 | `绝地武士` Python 的自动补全工具 |
| 3 | `泡菜共享` 具有并发支持的小型“搁置”式数据存储 |
| 4 | `提示工具包` 用于在 Python 中构建强大的交互式命令行的库 |
| 5 | `皮格门斯` 用 Python 编写的语法高亮包 |
| 6 | `简单通用` 简单的通用函数 |
| 7 | `性状` Python 应用程序的配置系统。 |

一般来说，所有依赖项都会自动安装。另外，您可以使用 `pip` 单独安装它们。