# Lolcode - 简介和环境设置

* * *

LOLCODE 是一种深奥的编程语言，其灵感来自互联网上的有趣事物。它旨在测试编程语言设计的边界。

本章将让您熟悉设置 LOLCODE 的本地环境、在 Windows 上安装它以及在[Tutorialspoint-codingground 在线执行其脚本。](https://www.tutorialspoint.com/codingground.htm)

## 设置本地环境

LOLCODE 解释器是用 C 语言编写的。它可以在多个平台上解释用 LOLCODE 语言编写的代码。LOLCODE 解释器称为 lci，代表 LOLCODE 解释器。

请注意，LOLCODE 官方仅支持直接安装 MAC 操作系统的解释器。要在您的操作系统中安装 LOLCODE，您需要按照以下步骤操作 -

*   按 Command+空格键，然后输入**Terminal**，然后按**Enter/Return**键
*   在终端应用程序中运行
*   $ git 克隆[https://github.com/justinmeza/lci.git](https://github.com/justinmeza/lci)
*   $ CD LCI
*   $ cmake.
*   $ make && 进行安装

## 在 Windows 上安装

如果您需要在 Windows 操作系统上安装 LOLCODE，请执行以下步骤 -

*   首先将 MinGW 和 Python 添加到环境变量路径中。为此，请右键单击**“我的电脑”，**选择**“属性”，**然后选择**“高级系统设置”。**选择**环境变量**。在此框中，选择**PATH**变量，然后单击**“编辑”**。

*   现在，将“;C:\MinGW\bin;C:\Python32”添加到该路径的末尾。

*   接下来，打开**命令提示符**并使用“cd”命令导航到项目目录。

*   运行脚本 install.py。

## 使用TutorialsPoint 在线执行脚本 -codingground

要轻松快速地执行脚本，请使用TutorialsPoint 提供的[codingground平台。](https://www.tutorialspoint.com/codingground.htm)为此，请访问以下链接在线执行脚本 -

[https://www.tutorialspoint.com/execute_lolcode_online.php](https://www.tutorialspoint.com/execute_lolcode_online.php)