# 使用 Selenium 库与浏览器一起工作

在本章中，我们将学习如何在 Ride 中使用 Robot Framework 和 Selenium Library 与浏览器一起工作。

*   Ride 中的项目设置
*   导入 Selenium 库
*   使用 Chrome 浏览器的测试用例
*   使用 Firefox 浏览器的测试用例

## Ride 中的项目设置

我们将首先在 Ride 中创建一个与浏览器一起使用的项目。从命令行使用 `ride.py` 打开 Ride。

![骑行中的项目设置](img/babfdced30e032b73820ef7101a3177f.png)

单击 `“新建项目”` 并为您的项目命名。

![给你的项目命名](img/073566b69be619f5409f57d650ef8809.png)

给出的名称是 `BrowserTestCases`。单击“确定”保存项目。右键单击创建的项目名称，然后单击 `“新建测试用例”`。

![浏览器测试用例](img/dfd81ddfd1f1f7ceca26e9e4605c5034.png)

![浏览器测试用例 Ex](img/95a569d1a0098a17b0032bd25b6cf0c8.png)

为测试用例命名并单击“确定”。

![取名字](img/8efc39d2cdc035d92732b4699700c4c9.png)

我们已经完成了项目设置。现在，我们将为浏览器编写测试用例。

## 导入 Selenium 库

为了与浏览器一起工作，我们需要在 Robot 中导入 Selenium 库。我们可以这样做：

前往 [https://robotframework.org/](https://robotframework.org/)

![导入 Selenium 库](img/9e8f7b1cc4c446da73c01622c62aef89.png)

在左侧，选择“库”选项。

![库选项](img/1ba757fb448e02be9786b201e48a61e0.png)

从上面选择外部选项，它将列出所有可供使用的库。

![外部选项](img/f2f2d87df2844cde53685ec232e36a51.png)

单击 `SeleniumLibrary`。

您将被重定向到 GitHub 存储库，如下所示：

![github 仓库](img/40d76285b554975bedabe3c835f8e410.png)

对于 `seleniumlibrary` 的安装，我们可以使用 GitHub 中的命令并使用 `pip` 进行安装。

### 命令

```
pip install --upgrade robotframework-seleniumlibrary
```

![Selenium 库](img/653a4517e457bba79d694a9654766b5f.png)

Selenium 库安装在 Python 的 `lib` 文件夹内，如下所示：

![库已安装](img/57a01d438fa73054162e072fb102d38d.png)

安装完成后，我们必须在 Ride 中导入库，如以下步骤所示。

单击左侧的项目并使用“添加导入”中的库：

![添加导入](img/22f1dbab37dcdd1a76792636d1067093.png)

单击“库”后，将出现一个屏幕，您需要在其中输入库名称：

![单击库](img/c30a8199dfbc2e9e5b3a47b4c588698a.png)

单击“确定”，该库将显示在设置中。

![显示的设置](img/fd1ad3326506a3172931bc24eeeaddd8.png)

给定的名称必须与站点包中安装的文件夹的名称匹配。如果名称不匹配，库名称将为红色，如下所示：

![站点包](img/1a606c539d1958f36b8ea9c859ce6d31.png)

红色的库导入表示该库在 Python 中不存在。至此，我们已经完成了 Selenium 库的导入。

## 使用 Chrome 浏览器的测试用例

要在 Robot 中使用 Chrome 浏览器，我们需要首先安装 Chrome 的驱动程序，以便与 Selenium 配合使用。这些驱动器可在 Selenium 网站上找到：[https://www.seleniumhq.org/](https://www.seleniumhq.org/)。

![Chrome 浏览器](img/40254aa38a8efde2eeba408ead0826bf.png)

单击 `“下载 Selenium”`，如上面的屏幕截图所示。

在下载部分，转至 `Third Party Browser Drivers NOT DEVELOPED by seleniumhq` 并选择 Google Chrome 驱动程序，如下面突出显示的部分所示。

![下载部分](img/11484303724fd4251b25b2778e650557.png)

这里我们有可用于浏览器的各种驱动程序的列表。对于 Chrome，单击 `Google Chrome 驱动程序` 并根据您的操作系统下载最新的驱动程序。

![镀铬驱动程序](img/73d6375111282aff3089ec2a2c96c0d3.png)

单击最新版本。它将根据操作系统（windows、linux 和 mac）显示下载。

![操作系统](img/6e4dd42cf6ab640a402579f465eaf812.png)

从上面的列表中下载根据您的操作系统的版本。它会下载 zip 文件。文件下载后，解压缩并将 `.exe` 驱动程序文件复制到 Python 文件夹。

我们将文件复制到 `C:\Python27\Scripts`。

![压缩文件](img/17de902d7aa977aa4b721a937a45b051.png)

现在我们已经完成了 Chrome 驱动程序的安装。我们可以开始编写将打开浏览器和关闭浏览器的测试用例。

返回 Ride，输入关键词 `打开浏览器`。

Ride 可帮助您使用与其内置工具一起使用的关键字。输入命令并按 `ctrl+空格键`。您将获得该命令的所有详细信息，如下所示：

![Ctrl 空格键](img/ef25b6509ffe737032650072306d9d2a.png)

它提供了命令的详细信息以及如何使用它的示例。在测试用例中，我们将在 Chrome 中打开网站 [https://www.tutorialspoint.com/](https://www.tutorialspoint.com/)，测试用例详细信息如下：

![ctrl 空格键 Ex](img/fdaa9a09e63a2f0b154dfcc99ee2ba99.png)

现在让我们运行这个测试用例来查看输出：

![运行测试用例](img/8f9b814c471fe93fb3e750ccb7b9672f.png)

![运行测试用例Ex](img/5e8ae3f8f1591dc5a68ed1dd33bbcf4b.png)

测试用例已通过；我们可以看到该网站已在 Chrome 浏览器中打开。

我们将添加更多测试用例，如下：

![测试用例通过](img/386d1f6b43157d8ba89c13de7841c545.png)

*   在 Chrome 浏览器中打开浏览器 - URL - [https://www.tutorialspoint.com/](https://www.tutorialspoint.com/)
*   捕获页面屏幕截图 - 图像名称为 `page.png`
*   关闭浏览器

以下是上述测试用例执行的报告和日志的详细信息。

### 报告

![执行的测试用例](img/0c6fe54c5b7ff11101cd9474b048d660.png)

### 日志

![测试用例执行日志](img/a2628ee1894e38885353c42b495b1a42.png)

### 日志中的测试用例详细信息

![测试用例日志](img/f59a9a6d09487eef167e4107e4460a49.png)

![测试用例日志Ex](img/d621ea98cb51a912a8b52a017b13c754.png)

![测试用例日志 Exs](img/f5b2af32560db42c807059198a3cf694.png)

## 使用 Firefox 浏览器的测试用例

安装 Firefox 驱动程序并将其保存在 Python 脚本文件夹中。

### 火狐浏览器测试用例

![对于火狐浏览器](img/2317d305ad73130eb267be4284e1a933.png)

![适用于 Firefox Ex](img/304d032081bf8aeb06f3dab51e359ace.png)

## 结论

我们已经了解了如何安装 Selenium 库和浏览器驱动程序以与 Robot 框架中的浏览器配合使用。使用 Selenium 库关键字，我们可以在浏览器中打开任何给定的链接并与其交互。测试用例执行的详细信息以报告和日志的形式提供，其中给出了执行所需的时间。