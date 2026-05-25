# Selenium - 环境设置

* * *

为了开发 Selenium RC 或 WebDriver 脚本，用户必须确保已完成初始配置。设置环境涉及以下步骤。

*   下载并安装 Java
*   下载并配置 Eclipse
*   配置 FireBug 和 FirePath
*   配置 Selenium RC
*   配置 Selenium WebDriver

## 下载并安装 Java

我们需要安装 JDK（Java 开发工具包）才能使用 Selenium WebDriver/Selenium。让我们看看如何下载并安装 Java。

**步骤 1** - 导航至 UR。

[https://www.oracle.com/technetwork/java/javase/downloads/index.html](https://www.oracle.com/technetwork/java/javase/downloads/index.html)

**步骤 2** - 转到“下载”部分并选择“JDK 下载”。

![SeleniumIDE 30](img/a3bff4d1f3b46e751baf2aace14e066e.png)

**步骤 3** - 选择“接受许可协议”单选按钮。

![SeleniumIDE 31](img/47a158d8a9305730c78c7f97757480ed.png)

**步骤 4** - 选择适当的安装。在本例中，它是“Windows 7-64”位。单击相应的链接并将 .exe 文件保存到您的磁盘。

![SeleniumIDE 32](img/5942e38ad49666664ca7a24b0c79e56b.png)

**步骤 5** - 运行下载的 exe 文件以启动安装程序向导。单击“下一步”继续。

![SeleniumIDE 33](img/ded3eb6e612869d5b6e7c0175c6085b2.png)

**步骤 6** - 选择功能并单击“下一步”。

![SeleniumIDE 34](img/47ff6c59c25eca33a9e2a7cd1e21cb5e.png)

**步骤 7** - 安装程序被提取，其进度显示在向导中。

![SeleniumIDE 35](img/0906498d64cadba09d07cfcf2dfb88d0.png)

**步骤 8** - 用户可以选择安装位置并单击“下一步”。

![SeleniumIDE 36](img/b0af62b2bce1119063ff387eb8096696.png)

**步骤 9** - 安装程序安装 JDK 并复制新文件。

![SeleniumIDE 37](img/0a32b4b11958efa316ede51f23135281.png)

**步骤 10** - 安装程序安装成功并向用户显示相同的内容。

![SeleniumIDE 38](img/d5c6be6ff37504d1cf65f4d34f706cb8.png)

**步骤 11** - 要验证安装是否成功，请转到命令提示符并键入“java”作为命令。该命令的输出如下所示。如果Java安装不成功或尚未安装，则会抛出“未知命令”错误。

![SeleniumIDE 48](img/7cb8cf4b50db16af925da6c894819d84.png)

## 下载并配置 Eclipse

**步骤 1** - 导航到 URL： https: [//www.eclipse.org/downloads/](https://www.eclipse.org/downloads/)并根据您的操作系统架构下载适当的文件。

![SeleniumIDE 39](img/d5fca274d1d007210de3c7ab068e02ce.png)

**步骤 2** - 单击“下载”按钮。

![SeleniumIDE 40](img/4df861ba263da7be11de6fecdbfbdd61.png)

**步骤 3** - 下载将为压缩格式。解压缩内容。

![SeleniumIDE 41](img/bef555b33a0770cafb012ee16a52b3ea.png)

**步骤 4** - 找到 Eclipse.exe 并双击该文件。

![SeleniumIDE 42](img/32adcdae2c25952542fe7c2f9c805fba.png)

**步骤 5** - 要配置工作区，请选择必须进行开发的位置。

![SeleniumIDE 43](img/4784b5985a435cc31f3255701ef95dc2.png)

**步骤 6** - Eclipse 窗口打开，如下所示。

![SeleniumIDE 44](img/1a07bb334cd13f33768e50f49faf3cd2.png)

## 配置 FireBug 和 FirePath

要使用 Selenium RC 或 WebDriver，我们需要根据 XPath 或 ID 或名称等来定位元素。为了定位元素，我们需要工具/插件。

**步骤 1** - 导航到 URL： https: [//addons.mozilla.org/en-US/firefox/addon/firebug/](https://addons.mozilla.org/en-US/firefox/addon/firebug/)并下载插件。

![SeleniumIDE 62](img/88ddd084d8430bec49877afc450ca46c.png)

**步骤 2** - 向用户显示附加安装程序，并在单击“安装”按钮后安装。

![SeleniumIDE 63](img/d431decdee783b4ddbd37bb7a8a220fd.png)

**步骤 3** - 安装后，我们可以通过导航到“Web Developer”>>“Firebug”来启动插件。

![SeleniumIDE 64](img/4054ed9893b078d9ede93ae08385dd93.png)

**步骤 4** - FirePath，一个在 Firebug 中工作的插件，可以帮助用户获取元素的“XPath”。[通过导航到“ https://addons.mozilla.org/en-US/firefox/addon/firepath/](https://addons.mozilla.org/en-US/firefox/addon/firepath/) ”来安装 FirePath

![SeleniumIDE 65](img/22579c422c25384afb214eec409dfcf1.png)

**步骤 5** - 向用户显示附加安装程序，并在单击“安装”按钮后安装。

![SeleniumIDE 66](img/22999daaaa9778c6763dc8c9f34edb82.png)

**步骤 6** - 现在通过导航到“Tools”>>“Webdeveloper”>>“Firebug”来启动“Firebug”。

![SeleniumIDE 67](img/f28d3962aad7e6d2f722b43e4e6b7a69.png)

### 例子

现在让我们通过示例来了解如何使用 FireBug 和 FirePath。为了进行演示，我们将使用 www.google.com 并捕获“google.com”文本框的属性。

**步骤 1** - 首先单击以下屏幕截图中突出显示的箭头图标，并将其拖动到我们要捕获其属性的对象。对象的 HTML/DOM 将显示如下。我们能够捕获可以与之交互的输入文本框的“ID”。

![SeleniumIDE 68](img/fd3469ef74de77680367eb9a5937ee6e.png)

**步骤 2** - 要获取对象的 XPath，请转到“firepath”选项卡并执行以下步骤。

*   单击间谍图标。
*   选择我们想要捕获 XPath 的控件。
*   将生成所选控件的 XPath。

![SeleniumIDE 69](img/9bf7555665e452342454127df378a921.png)

## 配置 Selenium RC

现在让我们看看如何配置 Selenium 远程控制。我们将在后面的章节中了解如何使用 Selenium RC 开发脚本，但现在我们仅了解其中的配置部分。

**步骤 1** - 导航到 Selenium 下载部分[http://www.seleniumhq.org/download/](http://www.seleniumhq.org/download/)并通过单击版本号下载 Selenium Server，如下所示。

![SeleniumIDE 45](img/cda20de7f1b82c6006914a7ee6494fb6.png)

**步骤 2** - 下载后，我们需要启动 Selenium 服务器。为此，请打开命令提示符并导航到保存下载的 JAR 文件的文件夹，如下所示。

![SeleniumIDE 46](img/ff982866f0a3477874f4f87263f4fbb7.png)

**步骤 3** - 要启动服务器，请使用命令“java -jar <<下载的 jar 名称 >>”，如果 java JDK 安装正确，您将收到如下所示的成功消息。现在我们可以开始编写 Selenium RC 脚本了。

![SeleniumIDE 47](img/f8e023114fd8d35e7b1de19840d4b392.png)

## 配置 Selenium WebDriver

现在让我们看看如何配置 Selenium WebDriver。我们将在后面的章节中了解如何使用 Selenium WebDriver 开发脚本，但现在我们仅了解其配置部分。

**步骤 1** - 导航到 selenium 下载部分[http://www.seleniumhq.org/download/](http://www.seleniumhq.org/download/)并通过单击版本号下载 Selenium WebDriver，如下所示。

![SeleniumIDE 49](img/3df5b80daede92f976846efd81aacda5.png)

**步骤 2** - 下载的文件为压缩格式，必须解压缩内容才能将其映射到项目文件夹。

![SeleniumIDE 49](img/8c35db1f2a51134ca20380450ea719f2.png)

**步骤 3** - 解压缩的内容将显示如下。如何将其映射到项目文件夹以及如何开始编写脚本将在 webDriver 章节中讨论。

![SeleniumIDE 51](img/e666a8a03985d85fc532ba44c6689c7d.png)