# NHibernate - 环境设置

* * *

要开始使用 NHibernate，我们需要 Visual Studio 和 NHibernate 包。

## 视觉工作室安装

Microsoft 提供了Visual Studio 的**免费版本**，其中还包含**SQL Server**，可以从 [https://www.visualstudio.com](https://www.visualstudio.com/en-us/downloads/download-visual-studio-vs.aspx)下载以下是安装步骤。

**步骤 1** - 下载完成后运行安装程序，然后将显示以下对话框。

![视觉工作室](img/0703982e5c750d6f5ca0143d72f93130.png)

**步骤 2** - 单击“安装”按钮，它将开始安装过程。

![安装过程](img/4b284af5f02bb1803fdcd2bdcb7136e7.png)

**步骤 3** - 安装过程成功完成后，您将看到以下对话框。

![安装过程完成](img/7578a707fa00874e2d6641fbd4034892.png)

**步骤 4** - 关闭此对话框并根据需要重新启动计算机。

**步骤 5** - 现在从“开始”菜单打开 Visual studio，这将打开以下对话框。第一次需要一些时间准备。

![Visual Studio 首次使用](img/d74bc646eaf38d887285873d4b64c97f.png)

**步骤 6** - 完成所有这些后，您将看到 Visual Studio 的主窗口。

![Visual Studio 的窗口](img/b9d7028eb19ae860a872fb01fd9d1124.png)

## NHibernate 包安装

NHibernate 是一个成熟的、开源的.NET 框架对象关系映射器。它得到积极开发，功能齐全，并在数千个成功项目中使用。您可以使用以下方法安装NHibernate包。

### 直接下载

*   [从https://sourceforge.net/](https://sourceforge.net/projects/nhibernate/files/NHibernate/4.0.4.GA/NHibernate-4.0.4.GA-bin.zip/download)下载 zip 文件，其中包含所需的所有二进制文件。

*   解压缩此 zip 文件并将所有这些二进制文件包含在您的项目中。

### 使用 NuGet 安装

*   安装 NHibernate 的另一种方法是使用 NuGet 安装 NHibernate 包，这是迄今为止将 NHibernate 合并到项目中的最简单方法。

*   它将下载所有 NHibernate 依赖项并创建对所有必需程序集的引用。

*   要安装 NHibernate，请在程序包管理器控制台中运行以下命令。

```
install-package NHibernate

```

![包管理器控制台](img/af6c9608fcc6bd2e04e81b3bf3cc46c1.png)

您现在可以开始申请了。