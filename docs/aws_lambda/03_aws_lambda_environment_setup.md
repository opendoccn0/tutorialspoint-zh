# AWS Lambda – 环境设置

* * *

在开始使用 AWS Lambda 之前，您需要登录 Amazon 控制台。AWS Lambda 支持两种 IDE：**Visual studio**和**Eclipse**。在本章中，我们将逐步详细讨论AWS Lambda的安装。

## 在 AWS 控制台中创建登录名

您可以使用 Amazon 免费套餐在 AWS 控制台中免费创建登录信息。您可以按照下面给出的步骤创建亚马逊登录名以使用亚马逊服务 -

### 步骤1

转到[https://aws.amazon.com/free/](https://aws.amazon.com/free/)并单击创建免费帐户。您可以看到如下所示的屏幕截图 -

![亚马逊免费套餐](img/652648ca86df77466bd987186ee525fe.png)

### 第2步

单击**“创建免费帐户”**按钮，您将被重定向到如下所示的屏幕 -

![创建免费帐户](img/971c67e840625985201e61bbc65231bf.png)

现在，根据您的选择在上面所示的表单中填写电子邮件地址、密码和 AWS 账户名称的详细信息，然后单击**继续**。

### 步骤3

现在，您可以找到如下所示的屏幕 -

![联系信息](img/431668036cbddc68f8f6328221264a83.png)

在此表格中输入所有必需的详细信息。

请注意，根据所选国家/地区，需要支付最低费用。一旦输入的详细信息得到验证，同样的金额将被退还。您需要信用卡或借记卡详细信息才能创建免费帐户。对于印度用户，将扣除**2 卢比并收取****1 美元**。一旦用户得到验证，该费用将退还给相应的卡用户。

请注意，该帐户是免费的，并且服务的使用受到限制。如果使用量超过限制，用户将被收取费用。

在上面显示的表格中输入详细信息后，单击**“创建帐户并继续”**。

您将被重定向到下一个屏幕，如下所示。

### 步骤4

您需要输入付款详细信息，即信用卡或借记卡，及其到期日期和持卡人姓名，如下所示 -

![支付信息](img/9c0d585c438808ee17977cf3926b29fd.png)

### 步骤5

输入所有详细信息后，单击**“安全提交”**，银行将验证该卡，并在您的手机上提供与该卡关联的**OTP 。**您可以找到一个窗口，如下所示 -

![卡详情](img/e7149f8c39506f339c99d8909453fc32.png)

现在，输入**OTP**详细信息并单击**“付款”**。您需要根据所选国家/地区付费。

### 步骤6

付款完成后，下一步是电话验证。您需要输入您的手机号码，如下所示 -

![电话验证](img/c4c61520c3011cecd162a2dc93a5bc7b.png)

填写详细信息后，单击**“立即致电我”**。AWS 将立即使用自动化系统进行呼叫。当通话时出现提示时，使用电话键盘将 AWS 网站上显示的 4 位数号码输入到您的手机上。这将验证您的号码，并且您将在创建登录时在开始时指定的邮件 ID 中收到邮件激活信息。

### 步骤7

单击邮件链接并输入帐户名或电子邮件 ID 和密码并登录 AWS 服务，如下所示 -

![帐户名称](img/88723609b0151a6937b2675291f002bf.png)

帐户名称显示在右上角，如上所示。您现在可以开始使用 AWS Lambda 服务。对于 AWS Lambda 服务，支持的语言包括 NodeJS、Python、Java、C# 和 Go。

## 安装 Visual Studio 2017

有 2 个与 AWS 兼容的 IDE：**Visual Studio**和**Eclipse**。在本节中，我们将讨论在 Windows、Linux Mac 上安装 Visual studio 2017。访问 Visual Studio 官方网站： https: [//www.visualstudio.com/downloads/](https://www.visualstudio.com/downloads/)。您可以找到如图所示的欢迎屏幕 -

下载社区版本，即**Visual Studio Community 2017，**现在免费进行练习。安装后，它将引导您完成安装步骤，您需要选择稍后使用的软件包。您可以选择**nodejs、python、c#**包供我们后续工作。

![视觉工作室](img/34a3cbcbc8fd01bc44ed6bd7bde0bb89.png)

## 针对 Visual Studio 2017 的 AWS 工具包支持

安装 Visual Studio 2017 后，您必须按照给定的步骤安装对 Visual Studio 2017 的 AWS Toolkit 支持 -

### 步骤1

转到[https://aws.amazon.com/visualstudio/](https://aws.amazon.com/visualstudio/)并下载适用于 Visual Studio 的 AWS 工具包。显示如下所示 -

![AWS 工具包](img/f5c9493a70b0115ce2de33ad22e23f81.png)

请注意，为 Visual Studio 2017 下载的包是**vsix**包。如果您的 Visual Studio 版本在 2013-2015 之间，它将安装**msi**安装程序。单击**下载**按钮，如下所示。

![AWS 工具包下载](img/957dc9686f8be91c997edbfa6b5a1871.png)

### 第2步

现在，双击下载的 vsix 软件包，它将运行您完成安装步骤，如下所示 -

![AWS安装](img/2178ec621971a78e8743632057ae1d19.png)

Visual Studio 安装成功后，您可以看到一个窗口，如下所示 -

![安装完成](img/e6133e1d80461d3d8af66b2cbfa6508c.png)

### 步骤3

现在，打开 Visual Studio 2017，您应该会看到来自 AWS 的欢迎页面，如下所示 -

![AWS 欢迎页面](img/ac1ba10d0d72d2a08d6fabf3d3c5a543.png)

请注意，您需要添加访问密钥、秘密密钥、帐号才能开始使用 Visual Studio.s 中的 AWS 服务

## 适用于 NodeJS 的 AWS Lambda BoilerPlate

您可以将其与**Visual Studio 代码**一起使用，如下所示。

### 步骤1

您可以从官方网站免费下载**Visual studio代码：https:** [//www.visualstudio.com/downloads/。](https://www.visualstudio.com/downloads/)Visual Studio 下载的主页如下所示 -

![视觉工作室代码](img/8a90c977b58335bea2f9655a9ed212ad.png)

### 第2步

现在，打开 Visual Studio 代码，如下所示 -

![打开视觉工作室](img/df76deeb011815a7c69f2d0519f1e87e.png)

### 步骤3

要安装对 AWS 的支持，扩展内提供了**对 Nodejs 选项的支持。**您可以搜索AWS，它将显示如下选项 -

![支持Nodejs](img/f77ded7fd9f552fb64c30b0b6287731c.png)

### 步骤4

**现在，在Nodejs**中安装 AWS Lambda 的样板，如下所示 -

![Nodejs 样板](img/d0d93ced54312ed674a73ee9e3761681.png)

### 步骤5

单击存储库并在 Visual Studio 中克隆它，以开始在 Visual Studio 中编写 Lambda 函数。它将您重定向到我们可以在 Visual Studio 中克隆的存储库： https: [//github.com/loganarnett/vscode-lambda-snippets](https://github.com/loganarnett/vscode-lambda-snippets)。现在，从Visual Studio 中的**“查看”选项打开命令选项板。**

![命令面板](img/a97a91904de673838f03adac47089ff9.png)

### 步骤6

单击它并选择 git clone ，如下所示 -

![克隆](img/7dddd37e8919130a71be471e9bc79f59.png)

### 步骤7

输入存储库 URL 并根据您的选择将其保存在本地。创建如下所示的**index.js**文件以使用 lambda 函数 -

![拉姆达函数](img/8ccdebf781573f92371cfa085c3d3c5f.png)

![Lambda 片段](img/4ba3685af2a8ef070505c53d8f309b8f.png)

## Eclipse IDE 的安装

现在，您必须安装最新的 eclipse Java EE IDE。您可以从 Eclipse 官方网站下载：[https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/)

![Eclipse IDE 安装](img/84bc380d755894f440c95914d34e78f6.png)

![Eclipse IDE Java](img/96749c2d7cca2fc0dc6b00d63a4f12f3.png)

## 对 Eclipse IDE 的 AWS Toolkit 支持

安装 Eclipse 后，执行以下步骤 -

### 步骤1

从菜单转到帮助并单击**安装新软件**。

### 第2步

在对话框顶部标有**“使用”**的文本框中输入[https://aws.amazon.com/eclipse 。](https://aws.amazon.com/eclipse)

 **### 步骤3

现在，从下面显示的列表中选择所需的**AWS 核心管理工具和其他可选项目。**

![核心管理工具](img/ae76395a51f67493a1f400fca457253e.png)

### 步骤4

现在，单击**“下一步”**。Eclipse 将引导您完成剩余的安装步骤，如下面给出的进一步步骤所示。

### 步骤5

AWS 核心模块显示在下面的网格中，如下面的屏幕截图所示 -

![AWS 核心模块](img/056eed620d22ad803b57894a5f6136fc.png)

### 步骤6

安装后，AWS 工具将在 Eclipse 中可用，如下所示 -

![日食工作表](img/d6fb475d3f1d21e303e90bf3ae144f49.png)

![Eclipse 工具](img/a188c8b619b155afbb5dce39a82d3aae.png)

### 步骤7

当您点击亚马逊服务时，您可以看到以下屏幕。

![亚马逊服务](img/9365f6a1c34dad64a8ad37509a2760cf.png)

现在，单击 AWS Explorer 查看可用的服务。我们将在接下来的章节中讨论如何使用已安装的 IDE。**