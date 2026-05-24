# Apache HttpClient - 环境设置

* * *

在本章中，我们将介绍如何在 Eclipse IDE 中为 HttpClient 设置环境。在继续安装之前，请确保您的系统中已安装 Eclipse。如果没有，请下载并安装 Eclipse。

有关 Eclipse 的更多信息，请参阅我们的[Eclipse 教程](/eclipse/index.htm)。

## 第 1 步 - 下载依赖 JAR 文件

打开HttpClient（组件）网站官方[主页](https://hc.apache.org/downloads.cgi)，进入下载页面

![HttpComponents 下载](img/58259af2cdf9da9a98254ad1dc239c76.png)

然后，下载最新稳定版本的***HttpClient***。在整个教程中，我们使用版本 4.5.6，因此下载文件**4.5.6.zip**。

在下载的文件夹中，您将找到一个名为**lib**的文件夹，其中包含要添加到项目的类路径中以使用 HttpClient 所需的 Jar 文件。

## 第 2 步 - 创建项目并设置构建路径

打开 eclipse 并创建一个示例项目。右键单击项目，选择选项**“构建路径”→“配置构建路径”**，如下所示。

![构建路径](img/6e7f6168f671093a7ec6d723dee60d67.png)

在**“库”选项卡的****“Java 构建路径”**框架中，单击**“添加外部 JAR”**。

****![添加外部罐子](img/f4c27bdf3c0599e0cc2acbc16317913b.png)

然后选择 lib 文件夹中的所有 jar 文件，然后单击**“应用并关闭”**。

![Jar 文件](img/1d50204a54ab598a97013c1fcc3963a8.png)

您已准备好在 eclipse 中使用 HttpClient 库。****