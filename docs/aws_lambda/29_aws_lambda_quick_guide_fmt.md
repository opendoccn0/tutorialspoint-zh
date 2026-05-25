# AWS Lambda 快速指南

## AWS Lambda 概述

**AWS Lambda** 是一项执行无服务器计算的服务，即无需任何服务器即可进行计算。该代码根据 AWS 服务中的事件响应执行，例如在 S3 存储桶中添加/删除文件、更新 Amazon DynamoDB 表、来自 Amazon API 网关的 HTTP 请求等。

要使用 **AWS Lambda**，我们只需将代码推送到 AWS Lambda 服务中即可。所有其他任务和资源（例如基础设施、操作系统、服务器维护、代码监控、日志和安全性）均由 AWS 负责。

**AWS Lambda** 支持 Java、NodeJS、Python、C#、Go、Ruby 和 Powershell 等语言。请注意，AWS Lambda 仅适用于 AWS 服务。

## 什么是 AWS Lambda？

AWS Lambda 官方文档给出的定义如下：

> AWS Lambda 是一项计算服务，让您无需预置或管理服务器即可运行代码。AWS Lambda 仅在需要时执行您的代码，并自动扩展，从每天几个请求到每秒数千个请求。您只需为消耗的计算时间付费 - 当您的代码未运行时无需付费。

## AWS Lambda 是如何工作的？

下面显示了通过五个简单步骤解释 AWS Lambda 工作原理的框图 -

![AWS lambda 框图](img/6cc9a3c83d2967da273eb861640320c4.png)

**步骤 1 -** 使用 AWS Lambda 支持的任何语言上传 AWS Lambda 代码，即 NodeJS、Java、Python、C# 和 Go。

**步骤 2 -** 这些是可以触发 AWS Lambda 的少数 AWS 服务。

**步骤 3 -** AWS Lambda，其中包含上传代码和发生触发器的事件详细信息。例如，来自 Amazon S3、Amazon API Gateway、DynamoDB、Amazon SNS、Amazon Kinesis、CloudFront、Amazon SES、CloudTrail、移动应用程序等的事件。

**步骤 4 -** 仅在以下情况下由 AWS 服务触发时执行 AWS Lambda 代码 -
*   用户在 S3 存储桶中上传文件
*   HTTP GET/POST 端点 URL 被命中
*   在 DynamoDB 表中添加/更新/删除数据
*   推送通知
*   数据流收集
*   网站托管
*   电子邮件发送
*   移动应用程序等

**步骤 5 -** 请记住，AWS 仅在执行 AWS Lambda 代码时收费，否则不收费。

## 使用 AWS Lambda 的优点

当您使用 AWS Lambda 时，它可以提供多种优势。本节详细讨论它们 -

### 轻松使用代码

AWS Lambda 为您提供上传代码的基础设施。它负责维护代码并在所需事件发生时触发代码。它允许您选择代码所需的内存和超时。

AWS Lambda 还可以根据事件触发器执行并行请求。

### 日志提供

AWS Lambda 提供代码执行次数、执行时间、消耗的内存等详细信息。AWS CloudWatch 收集所有日志，这有助于了解执行流程和调试代码。

### 根据使用情况计费

AWS Lambda 根据内存使用情况、发出的请求和执行情况进行计费，按最小 100 毫秒的增量计费。因此，对于 500 毫秒的执行，将每 100 毫秒计费一次。如果您指定 AWS Lambda 代码在 500 毫秒内执行，而执行时间仅为 200 毫秒，则 AWS 将仅根据所花费的时间向您计费，即执行 200 毫秒，而不是 500 毫秒。AWS 始终按使用的执行时间收费。如果该功能没有执行，则无需付费。

### 多语言支持

AWS Lambda 支持 Node.js 等流行语言。Node.js、Python、Java、C# 和 Go。这些都是广泛使用的语言，任何开发人员都会发现为 AWS Lambda 编写代码很容易。

### 易于代码编写和部署

Lambda 有许多选项可用于编写和部署代码。为了编写代码，您可以使用 AWS 在线编辑器、Visual Studio IDE 或 Eclipse IDE。它还支持无服务器框架，使 AWS Lambda 代码的编写和部署变得容易。除了 AWS 控制台之外，我们还有 AWS CLI 来创建和部署代码。

### 其他特性

您可以通过登录 AWS 免费套餐来免费使用 AWS Lambda。它为您提供一年免费服务。查看 AWS 免费套餐提供的免费服务。

## 使用 AWS Lambda 的缺点

尽管有很多优点，AWS Lambda 仍具有以下缺点 -
*   它不适合小型项目。
*   您需要仔细分析您的代码并决定内存和超时。如果您的函数需要的时间比分配的时间多，它将根据指定的超时终止，并且代码将不会完全执行。
*   由于 AWS Lambda 的基础设施完全依赖于 AWS，因此如果您的代码需要，您无法安装任何其他软件。

## 触发 AWS Lambda 的事件

可以触发 AWS Lambda 的事件如下：
*   进入 S3 对象
*   DynamoDB 表中数据的插入、更新和删除
*   来自 SNS 的推送通知
*   对 API 网关的 GET/POST 调用
*   CloudFront 中查看器或源请求/响应处的标头修改
*   AWS Kinesis 数据流中的日志条目
*   CloudTrail 中的日志历史记录

## AWS Lambda 的用例

AWS Lambda 是一项主要用于运行后台进程的计算服务。与其他 AWS 服务一起使用时可能会触发。我们可以使用 AWS Lambda 的 AWS 服务列表如下：

### S3 对象和 AWS Lambda

当 S3 中存在任何文件上传时，Amazon S3 会将事件详细信息传递给 AWS Lambda。文件上传或删除文件或移动文件的详细信息将传递到 AWS Lambda。AWS Lambda 中的代码可以在收到事件详细信息时采取必要的步骤。例如，创建插入 S3 的图像的缩略图。

### DynamoDB 和 AWS Lambda

当表中有数据添加、更新和删除时，DynamoDB 可以触发 AWS Lambda。AWS Lambda 事件包含有关插入/更新或删除的 AWS DynamoDB 表的所有详细信息。

### API 网关和 AWS Lambda

API Gateway 可以在 GET/POST 方法上触发 AWS Lambda。我们可以创建一个表单并与 API Gateway 端点共享详细信息，并将其与 AWS Lambda 一起使用以进行进一步处理，例如，在 DynamoDB 表中输入数据。

### SNS 和 AWS Lambda

SNS 用于推送通知、发送短信等。当 SNS 中发生任何推送通知时，我们可以触发 AWS Lambda。当 AWS Lambda 收到触发器时，我们还可以向该电话号码发送短信。

### 预定事件和 AWS Lambda

计划事件可用于 cron 作业。它可以触发 AWS Lambda 定期执行任务。

### CloudTrail 和 AWS Lambda

CloudTrail 有助于监控帐户日志。我们可以使用 AWS Lambda 来进一步处理 CloudTrail 日志。

### Kinesis 和 AWS Lambda

Kinesis 用于捕获/存储来自网站点击、日志、社交媒体源的实时跟踪数据，AWS Lambda 的触发器可以对此日志进行额外处理。

### CloudFront 和 Lambda@Edge

CloudFront 是一个内容交付网络，您可以在其中托管您的网站，Lambda@Edge 可用于处理来自查看器请求、源请求、源响应和查看器响应的标头。标头修改包括修改 cookie 数据、URL 重写、用于 AB 测试以更改发送给用户的响应、出于安全目的添加额外标头信息等任务。

## AWS Lambda 环境设置

在开始使用 AWS Lambda 之前，您需要登录 Amazon 控制台。AWS Lambda 支持两种 IDE：**Visual Studio** 和 **Eclipse**。在本章中，我们将逐步详细讨论 AWS Lambda 的安装。

### 在 AWS 控制台中创建登录名

您可以使用 Amazon 免费套餐在 AWS 控制台中免费创建登录信息。您可以按照下面给出的步骤创建亚马逊登录名以使用亚马逊服务 -

#### 步骤 1

转到 [https://aws.amazon.com/free/](https://aws.amazon.com/free/) 并单击创建免费帐户。您可以看到如下所示的屏幕截图 -

![亚马逊免费套餐](img/652648ca86df77466bd987186ee525fe.png)

#### 步骤 2

单击 **“创建免费帐户”** 按钮，您将被重定向到如下所示的屏幕 -

![创建免费帐户](img/971c67e840625985201e61bbc65231bf.png)

现在，根据您的选择在上面所示的表单中填写电子邮件地址、密码和 AWS 账户名称的详细信息，然后单击 **继续**。

#### 步骤 3

现在，您可以找到如下所示的屏幕 -

![联系信息](img/431668036cbddc68f8f6328221264a83.png)

在此表格中输入所有必需的详细信息。

请注意，根据所选国家/地区，需要支付最低费用。一旦输入的详细信息得到验证，同样的金额将被退还。您需要信用卡或借记卡详细信息才能创建免费帐户。对于印度用户，将扣除 **2 卢比** 并收取 **1 美元**。一旦用户得到验证，该费用将退还给相应的卡用户。

请注意，该帐户是免费的，并且服务的使用受到限制。如果使用量超过限制，用户将被收取费用。

在上面显示的表格中输入详细信息后，单击 **“创建帐户并继续”**。

您将被重定向到下一个屏幕，如下所示。

#### 步骤 4

您需要输入付款详细信息，即信用卡或借记卡，及其到期日期和持卡人姓名，如下所示 -

![支付信息](img/9c0d585c438808ee17977cf3926b29fd.png)

#### 步骤 5

输入所有详细信息后，单击 **“安全提交”**，银行将验证该卡，并在您的手机上提供与该卡关联的 **OTP**。您可以找到一个窗口，如下所示 -

![卡详情](img/e7149f8c39506f339c99d8909453fc32.png)

现在，输入 **OTP** 详细信息并单击 **“付款”**。您需要根据所选国家/地区付费。

#### 步骤 6

付款完成后，下一步是电话验证。您需要输入您的手机号码，如下所示 -

![电话验证](img/c4c61520c3011cecd162a2dc93a5bc7b.png)

填写详细信息后，单击 **“立即致电我”**。AWS 将立即使用自动化系统进行呼叫。当通话时出现提示时，使用电话键盘将 AWS 网站上显示的 4 位数号码输入到您的手机上。这将验证您的号码，并且您将在创建登录时在开始时指定的邮件 ID 中收到邮件激活信息。

#### 步骤 7

单击邮件链接并输入帐户名或电子邮件 ID 和密码并登录 AWS 服务，如下所示 -

![帐户名称](img/88723609b0151a6937b2675291f002bf.png)

帐户名称显示在右上角，如上所示。您现在可以开始使用 AWS Lambda 服务。对于 AWS Lambda 服务，支持的语言包括 NodeJS、Python、Java、C# 和 Go。

### 安装 Visual Studio 2017

有 2 个与 AWS 兼容的 IDE：**Visual Studio** 和 **Eclipse**。在本节中，我们将讨论在 Windows、Linux Mac 上安装 Visual Studio 2017。访问 Visual Studio 官方网站： [https://www.visualstudio.com/downloads/](https://www.visualstudio.com/downloads/)。您可以找到如图所示的欢迎屏幕 -

下载社区版本，即 **Visual Studio Community 2017**，现在免费进行练习。安装后，它将引导您完成安装步骤，您需要选择稍后使用的软件包。您可以选择 **nodejs、python、c#** 包供我们后续工作。

![视觉工作室](img/34a3cbcbc8fd01bc44ed6bd7bde0bb89.png)

### 针对 Visual Studio 2017 的 AWS 工具包支持

安装 Visual Studio 2017 后，您必须按照给定的步骤安装对 Visual Studio 2017 的 AWS Toolkit 支持 -

#### 步骤 1

转到 [https://aws.amazon.com/visualstudio/](https://aws.amazon.com/visualstudio/) 并下载适用于 Visual Studio 的 AWS 工具包。显示如下所示 -

![AWS 工具包](img/f5c9493a70b0115ce2de33ad22e23f81.png)

请注意，为 Visual Studio 2017 下载的包是 **vsix** 包。如果您的 Visual Studio 版本在 2013-2015 之间，它将安装 **msi** 安装程序。单击 **下载** 按钮，如下所示。

![AWS 工具包下载](img/957dc9686f8be91c997edbfa6b5a1871.png)

#### 步骤 2

现在，双击下载的 vsix 软件包，它将运行您完成安装步骤，如下所示 -

![AWS安装](img/2178ec621971a78e8743632057ae1d19.png)

Visual Studio 安装成功后，您可以看到一个窗口，如下所示 -

![安装完成](img/e6133e1d80461d3d8af66b2cbfa6508c.png)

#### 步骤 3

现在，打开 Visual Studio 2017，您应该会看到来自 AWS 的欢迎页面，如下所示 -

![AWS 欢迎页面](img/ac1ba10d0d72d2a08d6fabf3d3c5a543.png)

请注意，您需要添加访问密钥、秘密密钥、帐号才能开始使用 Visual Studio 中的 AWS 服务。

### 适用于 NodeJS 的 AWS Lambda BoilerPlate

您可以将其与 **Visual Studio Code** 一起使用，如下所示。

#### 步骤 1

您可以从官方网站免费下载 **Visual Studio Code**： [https://www.visualstudio.com/downloads/](https://www.visualstudio.com/downloads/)。Visual Studio 下载的主页如下所示 -

![视觉工作室代码](img/8a90c977b58335bea2f9655a9ed212ad.png)

#### 步骤 2

现在，打开 Visual Studio Code，如下所示 -

![打开视觉工作室](img/df76deeb011815a7c69f2d0519f1e87e.png)

#### 步骤 3

要安装对 AWS 的支持，扩展内提供了 **对 Nodejs 选项的支持**。您可以搜索 AWS，它将显示如下选项 -

![支持Nodejs](img/f77ded7fd9f552fb64c30b0b6287731c.png)

#### 步骤 4

现在，在 **Nodejs** 中安装 AWS Lambda 的样板，如下所示 -

![Nodejs 样板](img/d0d93ced54312ed674a73ee9e3761681.png)

#### 步骤 5

单击存储库并在 Visual Studio 中克隆它，以开始在 Visual Studio 中编写 Lambda 函数。它将您重定向到我们可以在 Visual Studio 中克隆的存储库： [https://github.com/loganarnett/vscode-lambda-snippets](https://github.com/loganarnett/vscode-lambda-snippets)。现在，从 Visual Studio 中的 **“查看”** 选项打开命令选项板。

![命令面板](img/a97a91904de673838f03adac47089ff9.png)

#### 步骤 6

单击它并选择 git clone，如下所示 -

![克隆](img/7dddd37e8919130a71be471e9bc79f59.png)

#### 步骤 7

输入存储库 URL 并根据您的选择将其保存在本地。创建如下所示的 **index.js** 文件以使用 lambda 函数 -

![拉姆达函数](img/8ccdebf781573f92371cfa085c3d3c5f.png)

![Lambda 片段](img/4ba3685af2a8ef070505c53d8f309b8f.png)

### Eclipse IDE 的安装

现在，您必须安装最新的 Eclipse Java EE IDE。您可以从 Eclipse 官方网站下载： [https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/)

![Eclipse IDE 安装](img/84bc380d755894f440c95914d34e78f6.png)

![Eclipse IDE Java](img/96749c2d7cca2fc0dc6b00d63a4f12f3.png)

## 对 Eclipse IDE 的 AWS Toolkit 支持

安装 Eclipse 后，执行以下步骤 -

### 步骤1

从菜单转到帮助并单击**安装新软件**。

### 第2步

在对话框顶部标有**“使用”**的文本框中输入`https://aws.amazon.com/eclipse`。

### 步骤3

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

现在，单击 AWS Explorer 查看可用的服务。我们将在接下来的章节中讨论如何使用已安装的 IDE。

AWS Lambda 是一项无需任何服务器即可计算代码的服务。据说这是无服务器计算。该代码是根据 AWS 服务中的事件响应执行的，例如在 S3 存储桶中添加/删除文件、更新 Amazon DynamoDB tables、来自 Amazon API 网关的 HTTP 请求等。

AWS Lambda 代码可以用 NodeJS、Java、C#、Python 和 Go 编写。本章将详细讨论在 AWS 控制台中创建 AWS Lambda 函数。

## AWS 控制台

通过链接 `https://aws.amazon.com/console` 登录 AWS 控制台。登录后，它会将您重定向到显示 AWS 服务的屏幕。

![AWS 控制台](img/e97ec6636cb21706cd76d2a827538b26.png)

## 示例：创建函数

让我们借助示例来了解 AWS 控制台的功能。单击 Lambda（如上标记），它将重定向到创建函数，如下所示 -

![创建函数](img/c17577c6ecfa3c6d4e5ccbf35ef483b2.png)

单击**创建功能**按钮，屏幕显示以下详细信息 -

![创建功能显示](img/c45836cd853108e501afa0ca2aec8027.png)

请注意，默认情况下，该选项是**从头开始创作**。此选项允许您从头开始编写 Lambda 代码。它只有一个带有**hello world**消息的简单函数。

第二个选项**蓝图**具有以下详细信息。

![蓝图](img/74045dbee036465fc0c2c56a7398fc4a.png)

它以 AWS Lambda 可用的语言提供了已为某些 aws 服务编写的代码的详细信息。如果您需要为任何服务编写 AWS Lambda 代码，您可以检查**蓝图**并开始使用。

第三个选项**无服务器应用程序存储库**具有无服务器应用程序的设置，这将有助于部署 AWS Lambda 代码。

在进一步的讨论中，我们将研究第一个选项，即使用**Author from scrap**来创建 AWS lambda 函数。

在我们创建 Lambda 函数之前，需要一个角色，即使用 AWS 服务和 aws lambda 的权限。稍后必须将角色分配给 aws lambda 函数。

## 在 AWS 控制台中创建角色

要在 AWS 控制台中创建角色，请转到 AWS 控制台服务并单击 IAM，如下所示 -

![角色创建](img/42e1e9728a101916932bb65f685be5c1.png)

现在，如果您单击**IAM**，您将看到如下所示的屏幕 -

![仪表板](img/ddd6973a15032d438a4b4c7add4e77b8.png)

如果您选择**Roles**，您可以在屏幕上看到以下按钮 -

![创建角色按钮](img/90b72ddad23d8da2f63d41fb88507acc.png)

现在，单击**创建角色**。它将要求您选择需要使用创建的角色的服务。

![创建角色服务](img/1d1cb68fa2083a72936f3a6596c8e9d9.png)

由于我们需要将此角色与 AWS Lambda 一起使用，因此选择**Lambda**并单击**下一步：权限**按钮，如上所示。下一个屏幕显示根据 AWS 服务可用的策略名称。您可以从这里选择政策 -

![附加权限策略](img/20b79ac70d3de3fdf97a3128550aa9d2.png)

例如，如果您希望 AWS Lambda 能够与 S3 和 DynamoDB 配合使用，则需要选择策略。在搜索框中，输入 AWS 服务并单击复选框。您可以选择多个策略，然后单击**“下一步：审核”**。

也可以创建您自己的策略。例如，有一个 dynamodb 表，您只需授予该表权限，在这种情况下您可以创建策略。

单击**创建策略**按钮，如上面的屏幕所示。以下是屏幕上显示的详细信息。

![创建政策](img/f933fbe2296ed76cef75b443224e0ee1.png)

选择您要为其创建策略的**服务。**稍后它将显示操作、**资源**和**请求条件**的数据。

![请求条件](img/532aee0d3a14088be165f043eea34800.png)

现在，我们应该选择服务。让我们从搜索中选择**AWS Dynamodb**。**操作**有以下详细信息 -

![AWS 动态数据库](img/825c4455106205241fd5e2e9b0807fd3.png)

现在，输入您想要给予 DynamoDB 的**访问级别。**然后，**资源**将显示以下详细信息 -

![资源](img/37c0f253a87871bf953d34bed031ee57.png)

现在，选择表资源类型。您可以看到以下输出 -

![表资源](img/432ed13d50a0930374a4609f7c6fbaf0.png)

对于表的权限，您需要**添加 ARN**。ARN 是在 AWS DynamoDB 中创建的表所特有的详细信息。当在 dynamodb 中创建表时，您将获得详细信息。

如果您单击**添加 ARN**，它将显示以下详细信息 -

![添加 ARN](img/12e360118dffef047e2f9b13b0702d54.png)

现在，如果您输入**ARN**和**区域，**则会填充账户和**表名称。**您应该单击**“添加”**按钮来添加策略。同样，您可以为其他服务创建策略。

![角色描述](img/d10fb0533a40556f7c17fae594107193.png)

在这里，我们选择了两个策略**AmazonS3FullAccess**和**AmazonDynamoDBFullAccess**。我们已授予该角色对 S3 和 DynamoDB 的完全访问权限。但是，建议您仅向必要的存储桶和表授予权限。

**您可以按照前面讨论的步骤使用 ARN**创建策略。

### 步骤1

单击**“创建角色”**按钮创建角色。所有创建的角色都显示如下 -

![创建角色显示](img/719ddcaa10bd83f6acc444251bafc910.png)

### 第2步

请注意，如果您需要对创建的角色进行任何修改，您可以选择所需的角色。如果我们选择**“从头开始创作”选项**，则必须输入**“名称”、“运行时”和“角色”**。

![作者从头开始](img/ff76003e18f1109e0c649ae5d33868b4.png)

### 步骤3

**您可以在运行时**下拉列表中观察以下详细信息-

![运行](img/786fdd31ce385a66d2e2650da3c7fb4e.png)

### 步骤4

您可以选择所需的运行时并如图所示继续。

![选择继续](img/4b11aea90935c637df53d402e8f0e3b5.png)

**角色**下拉菜单有以下选项 -

*   **选择现有角色 -**这将显示在 IAM 角色中创建的所有角色。
*   **从模板创建新角色 -**这将允许您创建角色并将显示为该角色选择的权限。观察屏幕截图以便更好地理解。
*   **创建自定义角色-**这允许用户创建我们之前讨论的策略。

### 步骤5

选择**运行时、角色**并添加函数。单击**“创建函数”**按钮来创建 lambda 函数。显示的下一个屏幕如下 -

![创建功能按钮](img/c30c23906c8bc6584a2d54241bdb7845.png)

## AWS Lambda 函数的部分内容

AWS Lambda 函数有两个部分：**配置**和**监控**。让我们详细讨论每一个。

## 配置

配置中包含以下功能。

**添加触发器**

需要添加到 AWS Lambda 函数的触发器显示如下 -

![添加触发器](img/74e741fc6eeba0ffe265d039aba9032e.png)

请注意，当我们选择触发器时，我们需要添加该触发器的配置详细信息。以 S3 触发器为例，我们需要选择 bucket 名称；对于 Dynamodb 触发器，我们需要选择表名称。

### 例子

让我们看一下 S3 触发器的配置详细信息示例 -

![配置](img/46629a00919a1c14ffc0e00af90e00cc.png)

现在，添加 S3 触发器的配置详细信息 -

![配置详情](img/679463c8c6b2b249b95dc3d9b544f6d6.png)

在这里，您需要选择**存储桶名称、**要触发 Lambda 的事件类型、前缀和过滤模式（如果有），然后**添加**触发器。

### 在 Lambda 中添加代码

现在，我们应该关注要编写的 Lambda 代码。要在 aws lambda 中添加代码，有三个选项 -

*   使用内联编辑器
*   使用 .zip 文件
*   从 Amazon S3 上传文件

如下面的屏幕截图所示 -

![截屏](img/3f58411063506bef9e8e651f497c6689.png)

让我们详细讨论它们中的每一个。

**使用内联编辑器**

您可以在其中编写代码的内联代码编辑器如下 -

![内联编辑器](img/cef42d71abcddfeb0b2b95c754ae54d4.png)

您可以通过选择您选择的语言来编写代码。您可以在此处再次选择运行时。

请观察以下屏幕截图以更好地理解 -

![运行时菜单](img/60c32b9f4f870a092d22cf53531083be.png)

代码必须写在**index.js.Handler**中。详细信息将根据运行时间而有所不同。对于**nodejs**，它是**filename.export函数**，现在是**index.lambda处理程序**。

**上传 .ZIP 文件**

您可以先编写代码，将其压缩，然后选择“**上传 .ZIP 文件”**来上传 zip 文件。

**从 Amazon S3 上传文件**

您可以将文件上传到 S3 存储桶中，然后选择选项**从 Amazon S3 上传文件**。

请注意，对于**.ZIP**和**S3**，无法更改运行时。

### 环境变量

它们接收键值对并与 AWS Lambda 代码共享。我们可以使用 AWS Lambda 中的环境变量来存储数据库连接详细信息、文件详细信息以存储输出、日志文件详细信息等。

![环境变量](img/dec9a0cb9d520a2731f2af76d629d0ad.png)

### 标签

它们是添加到 AWS Lambda 的键值对，以便在跨不同区域使用时更好地组织函数。对于简单的用例，这不是必需的。当创建大量 Lambda 函数时，标记有助于过滤和管理 Lambda 函数。

![标签](img/8491efebf7a89f4b939c591bdd37dbba.png)

### 执行角色

如果在创建 Lambda 函数时未正确完成，您可以在此处再次更改角色。您可以在此处更新或创建新角色。它提供了与创建 Lambda 函数开始时显示的选项相同的选项。

![执行角色](img/f3786799b8dc830e7fe3c5a47caca1d6.png)

### 基本设置

您需要在此处输入 Lambda 函数正在执行的操作的简短描述。选择 Lambda 函数所需的内存和超时。

![基本设置](img/6b0faf7acdc04ef616c5253f10694612.png)

### 网络

这允许您选择 VPC，从而允许您从 VPC 访问 Lambda 函数。默认情况下，未选择任何 VPC。

![网络](img/3464465be6c9b53a68c0d8f2843695c5.png)

### 调试和错误处理

对于调试和错误处理，您可以选择 AWS 服务发送详细信息。可用选项有**None、SNS**和**SQS**。

![调试和错误处理](img/066c79e1c00a8dc93f15a0e43650eda6.png)

### 并发性

这允许您为此函数分配允许的并发执行的特定限制。

![并发性](img/a2bb28024835dfc81c3d7f48f2334c1e.png)

### 审计与合规

其中包含在 AWS CloudTrail 的帮助下管理的日志。

![审计与合规](img/61061cea1b5b49a4a5062d85217da202.png)

完成后，您需要使用“保存”按钮保存更改，如下所示 -

![保存按钮.jpg](img/3ed71f3aa4b663e2c6daa8e3051b4c51.png)

现在，如果您单击**测试**按钮，它将要求测试事件。您可以通过示例测试事件，如下所示 -

创建的测试事件如下所示 -

![配置测试事件](img/e8c7a263c21b653cbaef11ba6c12219b.png)

现在，保存测试事件并单击测试按钮以查看 AWS Lambda 函数的执行情况 -

![执行结果](img/41d767f870849d0cf187067e31673444.png)

**index.js**的代码如下 -

```
exports.lambdahandler = (event, context, callback) => {
   // TODO implement
   console.log(event.key1);
   console.log(event.key2);
   console.log(event.key3);
   callback(null, 'Lambda test');
};
```

请注意，当出现错误或成功时，将调用回调函数。如果成功，您可以看到将显示**Lambda 测试。**

## 监控

选择监控选项卡可以查看 Lambda 函数的执行详细信息。图表显示了执行时间、发生的错误等详细信息。

![监控](img/938dacd96c3b3c9792049a7e260b9af2.png)

您还可以在 Cloudwatch 中查看日志。为此，请转到 AWS 服务并选择 cloudwatch，如下所示 -

![管理工具](img/5f31348f4b71135defce751a1d01a47a.png)

现在，从左侧选择日志并在过滤器中输入您的函数名称 -

![云观看](img/26c3d70164be911a08758a1173d4dc52.png)

AWS Lambda 函数在被调用时执行代码。本章详细讨论 AWS Lambda 函数生命周期中涉及的所有这些步骤。

## 构建 Lambda 函数的步骤

Lambda 函数的生命周期包括四个必要步骤 -

*   创作
*   部署
*   监控
*   故障排除

## 编写 Lambda 代码

AWS Lambda 函数代码可以用以下语言编写 -

*   NodeJS
*   Java
*   Python
*   C#
*   Go

我们可以使用 AWS 控制台、AWS CLI、Eclipse IDE、Visual Studio IDE、无服务器框架等为 AWS Lambda 编写代码。

下表显示了可用于编写 Lambda 函数的语言以及不同工具和 IDE 的列表 -

| 语言 | 用于编写 Lambda 代码的 IDE |
| --- | --- |
| NodeJS | AWS Lambda 控制台，Visual Studio IDE |
| Java | Eclipse IDE |
| Python | AWS Lambda 控制台 |
| C# | Visual Studio IDE，.NET Core |
| Go | AWS Lambda 控制台 |

## 部署 Lambda 代码

一旦您决定要编写 Lambda 函数的语言，有两种方法来部署代码 -

*   直接在 AWS 控制台编写代码
*   压缩或 jar 包含所有文件和依赖项的文件

但是，请记住，必须向 zip 文件授予适当的权限。

## 测试 Lambda 代码

可以针对 AWS 控制台内的事件测试 Lambda 代码。还可以从 AWS cli 和 serverless cli 测试 Lambda 函数。AWS 控制台还具有事件数据，可在测试 AWS Lambda 函数时用作示例事件。

## 监控 Lambda 函数

可以使用 AWS CloudWatch 来监控 Lambda 函数。我们可以用我们选择的语言添加必要的日志消息，并在 AWS CloudWatch 中看到相同的信息。

要开始编写 Lambda 函数，需要遵循一些模式。以下是编写 Lambda 函数时应遵循的主要核心概念：

### 处理程序

`Handler` 是开始执行的 AWS lambda 函数的名称。它出现在 AWS 控制台中，如下所示：

![处理程序](img/95ceaadbdf678acec23938f2de4f9996.png)

请注意，这里我们已将默认处理程序更改为另一个名称，并在处理程序中更新了相同的名称：

![默认处理程序](img/286aa3123e063695fc752c4745fbd210.png)

请注意，调用处理程序的方式与选择作为运行时的语言不同。

### 参数传递给处理程序

如果观察处理函数，传递的参数是`事件`、`上下文`和`回调函数`，如下所示：

![参数已通过](img/79e9c10fd7197866507507e4939add5e.png)

`事件`参数包含所用触发器的所有详细信息。

`上下文`参数基本上负责 Lambda 函数执行的运行时详细信息。我们可以使用`上下文`参数与 Lambda 函数进行交互。它包含 AWS Lambda 终止函数之前剩余的时间等详细信息，即创建 Lambda 函数时指定的超时、Lambda 函数的名称、cloudwatch 组名称、arn 详细信息等。

### 例子

让我们借助示例了解从 AWS Lambda 上下文对象获取的详细信息：

```javascript
exports.lambdahandler = (event, context, callback) => {
   // TODO implement
   console.log("context object details");
   console.log(JSON.stringify(context));
   callback(null, 'Lambda test');
};
```

当您执行上面所示的 Lambda 函数时，您可以看到以下输出：

### 输出

![概括](img/d39008f3da0057a771ce0b36bd488f9b.png)

上下文详细信息如下：

```json
{
   "callbackWaitsForEmptyEventLoop":true,"logGroupName":"/aws/lambda/myfirstlambdafunction",
   "logStreamName":"2018/05/20/[$LATEST]04f17ee4ff7048d5bb1fedffaa807c71","functionName":
   "myfirstlambdafunction","memoryLimitInMB":"128","functionVersion":"$LATEST","invokeid":
   "c931e21c-5bf3-11e8-acfe-47fdbb39eee9","awsRequestId":"c931e21c-5bf3-11e8-acfe-47fdbb39eee9",
   "invokedFunctionArn":"arn:aws:lambda:us-east-1:625297745038:function:myfirstlambdafunction"
}
```

观察它有诸如 `functionName`、`memorylimit`、`requestId` 等详细信息。

### 记录

当 AWS 函数执行时，Lambda 函数内添加的日志将显示在 AWS CloudWatch 中。日志语法将根据所选语言的不同而有所不同。例如在 `nodejs` 中，它是 `console.log`。

这是您可以在 AWSCloudWatch 中看到的输出：

![AWS云观察](img/55c09715a5e6144c8c05cce129b6cd86.png)

### 错误处理

AWS Lambda 函数提供了一个回调函数，用于通知 Lambda 函数发生了错误或成功。注意，这里我们使用了 `nodejs` 作为运行时。错误处理将根据所选语言而有所不同。

观察此处给出的示例以更好地理解：

```javascript
exports.lambdahandler = (event, context, callback) => {
   // TODO implement
   var error = new Error("There is error in code");
   callback(error);
};
```

### 输出

当您测试 Lambda 代码时，您可以找到如下所示的输出：

![执行结果失败](img/7fce4a12abc4b0c6576f1a67a8b5f7c5.png)

日志详细信息如下：

![日志输出](img/37bd19bc04a2ecd7ae000e5a209a5256.png)

Nodejs 是 AWS Lambda 函数支持的语言之一。Nodejs支持的版本是 `v6.10` 和 `v8.10`。在本章中，我们将详细了解 NODEJS 中 AWS Lambda 函数的各种功能。

## NodeJS 中的处理程序

要在 `nodejs` 中编写 AWS Lambda 函数，我们首先应该声明一个处理程序。Nodejs 中的处理程序是文件的名称和导出函数的名称。例如，文件名是 `index.js`，导出函数名是 `lambdahandler`，那么它对应的 handler 就是 `index.lambdahandler`。

观察此处显示的示例处理程序：

```javascript
exports.lambdahandler = function(event, context, callback) {   //code goes here}
```

## 传递给处理程序的参数

`Handler` 是构建 Lambda 函数的主要核心。该处理程序采用三个参数：`事件`、`上下文`和`回调`。

### 事件参数

它包含触发事件的所有详细信息。例如，如果我们使用 Lambda 函数在 S3 上触发，则事件将包含 S3 对象的详细信息。

### 上下文参数

它包含上下文的详细信息，例如 Lambda 函数的属性和配置详细信息。

### 回调函数

它有助于向呼叫者返回详细信息。回调的结构如下：

```javascript
callback(error, result);
```

回调函数的参数解释如下：

`错误` - 如果在执行 Lambda 函数期间发生任何错误，这将包含详细信息。如果 Lambda 函数成功，则可以将 `null` 作为回调函数的第一个参数传递。

`结果` - 这将提供 lambda 函数成功执行的详细信息。如果发生错误，结果参数将被忽略。

注意 - 不强制要求在 AWS Lambda 中使用回调函数。如果没有回调函数，则处理程序会将其返回为 `null`。

有效的回调签名如下：

```javascript
callback();                // It will return success, but no indication to the caller
callback(null);            // It will return success, but no indication to the caller
callback(null, "success"); // It will return the success indication to the caller
callback(error);           //  It will return the error indication to the caller
```

每当执行 AWS Lambda 时，错误或成功等回调详细信息都会与控制台消息（如果有）一起记录在 AWS CloudWatch 中。

## 在 Nodejs8.10 中使用 AWS Lambda

让我们了解如何在 `nodejs8.10` 中使用 AWS Lambda 并以同步和异步方式调用该函数。

### 以同步方式调用 Lambda 函数

以下示例向您展示了如何以同步方式调用 Lambda 函数：

```javascript
exports.handler = function(event, context, callback) {
   let arrItems = [4,5,6,8,9,10,35,70,80,31];
   function countevennumbers (items) {
      return new Promise(resolve => {
         setTimeout(() => {
            let a = 0;
            for (var i in items) {
               if (items[i] % 2 == 0) {
                  a++;
               } 
            }
            resolve(a);
         },2000);
      });
   }
   let evennumber = countevennumbers(arrItems);
   callback(null,'even numbers equals ='+evennumber);
};
```

在 AWS 控制台中测试此代码后，您可以观察到以下输出：

![偶数计数](img/bddf4e55d2767c138fadc364f54139c2.png)

请注意，上述代码的输出是一个 `Promise` 对象。它不给出计数，因为计数在 `setTimeout` 内递增，并且函数调用不会等待 `setTimeout` 内的执行并返回 `Promise` 对象。

如果我们在处理函数上有 `async/await`，将会从 lambda 函数获得准确的输出。

### 以异步方式调用 Handler

以下示例为您提供了有关以异步方式调用 Lambda 函数的想法：

```javascript
exports.handler = async function(event, context, callback) {
   let arrItems = [4,5,6,8,9,10,35,70,80,31];
   function countevennumbers (items) {
      return new Promise(resolve => {
         setTimeout(() => {
            let a = 0;
            for (var i in items) {
               if (items[i] % 2 == 0) {
                  a++;
               } 
            }
            resolve(a);
         }, 2000);
      });
   }
   let evennumber = await countevennumbers(arrItems);
   callback(null,'even numbers equals ='+evennumber);
};
```

我们在上面的代码中添加了 `async` 和 `await`。当我们在函数调用旁边使用 `await` 时，执行会暂停，直到函数内的 `promise` 得到解决。请注意，`await` 仅对 `异步` 函数有效。

在 AWS 控制台中测试此代码后，您可以观察到以下输出：

![偶数计数输出](img/e0bf6051980da24f6dd0ab4905790fe9.png)

## NodeJS 中的 ContextDetails

`Context` 对象提供详细信息，例如 Lambda 函数的名称、剩余时间（以毫秒为单位）、请求 ID、cloudwatch 组名称、超时详细信息等。

下表显示了上下文对象可用的方法和属性的列表：

### 可用于上下文对象的方法

| 先生编号 | 方法名称和描述 |
| :--- | :--- |
| 1 | `getRemainingTimeInMillis()` 此方法给出 Lambda 函数终止该函数之前的剩余时间（以毫秒为单位） |

### 可用于上下文对象的属性

| 先生编号 | 属性名称和描述 |
| :--- | :--- |
| 1 | `functionName` 这给出了 AWS Lambda 函数名称 |
| 2 | `functionVersion` 这给出了 AWS Lambda 函数执行的版本 |
| 3 | `invokedFunctionArn` 这将提供 ARN 详细信息。 |
| 4 | `memoryLimitInMB` 这显示了创建 Lambda 函数时添加的内存限制 |
| 5 | `awsRequestId` 这给出了 AWS 请求 ID。 |
| 6 | `logGroupName` 这将给出 cloudwatch 组的名称 |
| 7 | `logStreamName` 这将给出写入日志的 cloudwatch 日志流名称。 |
| 8 | `identity` 这将提供与 aws mobile sdk 一起使用时有关 amazon cognito 身份提供商的详细信息。详细信息如下：<br>- `identity.cognito_identity_id`<br>- `identity.cognito_identity_pool_id` |
| 9 | `clientContext` 这将是与 aws mobile sdk 一起使用时客户端应用程序的详细信息。详细信息如下：<br>- `client_context.client.installation_id`<br>- `client_context.client.app_title`<br>- `client_context.client.app_version_name`<br>- `client_context.client.app_version_code`<br>- `client_context.client.app_package_name`<br>- `client_context.custom` - 它具有来自移动客户端应用程序的自定义值的字典<br>- `client_context.env` - 它具有来自 AWS Mobile SDK 的环境详细信息 |

查看以下示例以更好地了解上下文对象：

```javascript
exports.handler = (event, context, callback) => {
   // TODO implement
   console.log('Remaining time =>', context.getRemainingTimeInMillis());
   console.log('functionName =>', context.functionName);
   console.log('AWSrequestID =>', context.awsRequestId);
   console.log('logGroupName =>', context.log_group_name);
   console.log('logStreamName =>', context.log_stream_name);
   console.log('clientContext =>', context.clientContext);
   callback(null, 'Name of aws Lambda is=>'+context.functionName);
};
```

在 AWS 控制台中测试此代码后，您可以观察到以下输出：

![成功日志](img/117ca1e3925f2cbe2e106f987a6833e2.png)

在 AWS 控制台中测试此代码后，您可以观察以下日志输出：

![日志输出测试](img/dd23ad1dd25313c335833a115646f235.png)

## 登录 NodeJS

我们可以使用 `console.log` 来登录 NodeJS。日志详细信息可以根据 Lambda 函数从 CloudWatch 服务中获取。

观察以下示例以更好地理解：

```javascript
exports.handler = (event, context, callback) => {
   // TODO implement
   console.log('Logging for AWS Lamnda in NodeJS');
   callback(null, 'Name of aws Lambda is=>'+context.functionName);
};
```

在 AWS 控制台中测试此代码后，您可以观察到以下输出：

![测试后输出](img/12416b238de7ccdbeec36eaaff6f74a7.png)

您可以从 CloudWatch 观察以下屏幕截图：

![截图云观看](img/99b79240dd9b3fdeea14e9045917a97d.png)

## NodeJS 中的错误处理

让我们了解 NodeJS 中的错误通知是如何完成的。观察以下代码：

```javascript
exports.handler = function(event, context, callback) {
   // This Source code only throws error. 
   var error = new Error("something is wrong");
   callback(error);   
};
```

![执行结果详情](img/ce20d7b4746c1da813901725cc42195b.png)

您可以在日志输出中观察到以下内容：

![日志输出观察](img/f13cf54a7231d8d7ac094e6cc14b8c5e.png)

回调中给出的错误详细信息如下：

```json
{
   "errorMessage": "something is wrong",
   "errorType": "Error",
   "stackTrace": [    "exports.handler (/var/task/index.js:2:17)"  ]
}
```

在本章中，让我们详细了解如何用 Java 详细创建一个简单的 AWS Lambda 函数。

## 在 Eclipse 中创建 JAR 文件

在继续在 AWS 中创建 lambda 函数之前，我们需要针对 Eclipse 的 AWS 工具包支持。有关安装的任何指导，您可以参考本教程中的环境设置章节。

完成安装后，请按照此处给出的步骤操作 -

### 步骤1

打开 `Eclipse IDE` 并使用 `AWS Lambda Java Project` 创建一个新项目。观察下面给出的屏幕截图以便更好地理解 -

![选择向导](img/0b7a8db1b9b1ae86c1397bf6d22d0d16.png)

### 第2步

一旦您选择“下一步”，它将重定向您到如下所示的屏幕 -

![Lambda Java 项目](img/5bd8aeb6283c3dae3a7ccbe636d3991f.png)

### 步骤3

现在，为输入类型自定义创建了默认代码。单击“完成”按钮后，项目将被创建，如下所示 -

![定制类型](img/6d60d111d25d20bcc404bc85afb4aa4d.png)

### 步骤4

现在，右键单击您的项目并将其导出。从导出向导中选择 `Java/JAR` 文件，然后单击下一步。

![导出向导](img/09687518808acc9233a7cdf8f9eb93fc.png)

### 步骤5

现在，如果您单击“下一步”，系统将提示您将文件保存到目标文件夹中，单击“下一步”时会询问该文件夹。

保存文件后，返回 AWS 控制台并创建适用于 Java 的 AWS Lambda 函数。

![适用于 Java 的 AWS 控制台](img/6b82d2b71d100139ceeb498ac9909d7d.png)

### 步骤6

现在，使用“上传”按钮上传我们创建的 `.jar` 文件，如下面的屏幕截图所示 -

![上传按钮](img/cd4d475c3dcc2a2d5ce3539ee7cd001d.png)

## Java 的处理程序详细信息

`Handler` 是包名和类名。请参阅以下示例以详细了解处理程序 -

### 例子

```java
package com.amazonaws.lambda.demo;

import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
public class LambdaFunctionHandler implements RequestHandler {
   @Override
   public String handleRequest(Object input, Context context) {
      context.getLogger().log("Input: " + input);

      // TODO: implement your handler
      return "Hello from Lambda!";
   }
}
```

从上面的代码中可以看出，处理程序将是 `com.amazonaws.lambda.demo.LambdaFunctionHandler`

现在，让我们测试更改并查看输出 -

![Lambda 函数处理程序](img/2ea82c77aa5cfb3734d2cb92867082b5.png)

![Lambda 函数处理程序输出](img/81675b82d45e7d26f0008aa5993f05f0.png)

## Java 中的上下文对象

与 AWS Lambda 执行的交互是使用上下文完成的。它提供了以下在 Java 中使用的方法 -

| 先生编号 | 上下文方法和描述 |
| :--- | :--- |
| 1 | `getMemoryLimitInMB()` 这将给出您在创建 lambda 函数时指定的内存限制。 |
| 2 | `getFunctionName()` 这将给出 lambda 函数的名称。 |
| 3 | `getFunctionVersion()` 这将给出 lambda 函数正在运行的版本。 |
| 4 | `getInvokedFunctionArn()` 这将给出用于调用该函数的 ARN。 |
| 5 | `getAwsRequestId()` 这将给出 aws 请求 ID。该 id 是为 lambda 函数创建的，并且是唯一的。如果您遇到任何问题，该 ID 可以与 aws support 一起使用。 |
| 6 | `getLogGroupName()` 这将给出与创建的 aws lambda 函数链接的 aws cloudwatch 组名称。如果 iam 用户没有 cloudwatch 日志记录的权限，则该值将为 null。 |
| 7 | `getClientContext()` 这将提供与 aws mobile sdk 一起使用时有关应用程序和设备的详细信息。它将提供版本名称和代码、客户端 ID、标题、应用程序包名称等详细信息。它可以为空。 |
| 8 | `getIdentity()` 这将提供与 aws mobile sdk 一起使用时有关 amazon cognito 身份的详细信息。它可以为空。 |
| 9 | `getRemainingTimeInMillis()` 当函数在指定的超时后终止时，这将给出剩余的执行时间（以毫秒为单位）。 |
| 10 | `getLogger()` 这将给出与上下文对象链接的 lambda 记录器。 |

现在，让我们更新上面给出的代码并观察上面列出的一些方法的输出。请观察下面给出的示例代码以更好地理解 -

```java
package com.amazonaws.lambda.demo;
import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
public class LambdaFunctionHandler implements RequestHandler<Object, String> {
   @Override
   public String handleRequest(Object input, Context context) {
      context.getLogger().log("Input: " + input);
      System.out.println("AWS Lambda function name: " + context.getFunctionName());
      System.out.println("Memory Allocated: " + context.getMemoryLimitInMB());
      System.out.println("Time remaining in milliseconds: " + context.getRemainingTimeInMillis());
      System.out.println("Cloudwatch group name " + context.getLogGroupName());
      System.out.println("AWS Lambda Request Id " + context.getAwsRequestId());

      // TODO: implement your handler
      return "Hello from Lambda!";
   }
}
```

运行上面给出的代码后，您可以找到如下输出 -

![上下文对象](img/0898c7a69246b94d34ff07180d12d492.png)

### 上下文日志

当您查看日志输出时，您可以观察到以下输出 -

![上下文日志](img/a52ea98fbaacc41f93b99ca0b1b8ca28.png)

为 Lambda 函数分配的内存为 512MB。分配的时间是25秒。上面显示的剩余时间是24961，单位是毫秒。因此，25000 - 24961（相当于 39 毫秒）用于执行 Lambda 函数。请注意，Cloudwatch 组名称和请求 ID 也会显示，如上所示。

请注意，我们使用以下命令在 Java 中打印日志 -

```java
System.out.println (“log message”)
```

CloudWatch 中也提供了相同的功能。为此，请转到 AWS 服务，选择 `CloudWatch` 服务并单击 `Logs`。

现在，如果您选择 Lambda 函数，它将按日期显示日志，如下所示 -

![日志日期明智](img/730addfe876fb99116e7e927e157c7e9.png)

## 使用 Java 登录

您还可以使用 Java 中的 `LambdaLogger` 来记录数据。观察以下显示相同内容的示例 -

### 例子

```java
package com.amazonaws.lambda.demo;
import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
import com.amazonaws.services.lambda.runtime.LambdaLogger;
public class LambdaFunctionHandler implements RequestHandler<Object, String> {
   @Override
   public String handleRequest(Object input, Context context) {
      LambdaLogger logger = context.getLogger();
      logger.log("Input: " + input);
      logger.log("AWS Lambda function name: " + context.getFunctionName()+"\n");
      logger.log("Memory Allocated: " + context.getMemoryLimitInMB()+"\n");
      logger.log("Time remaining in milliseconds: " + context.getRemainingTimeInMillis()+"\n");
      logger.log("Cloudwatch group name " + context.getLogGroupName()+"\n");
      logger.log("AWS Lambda Request Id " + context.getAwsRequestId()+"\n");

      // TODO: implement your handler
      return "Hello from Lambda!";
   }
}
```

上面显示的代码将为您提供以下输出 -

![记录Java](img/4a82f92bf19f035b5a7a5548455d5613.png)

CloudWatch 中的输出如下所示 -

![记录 Java 输出](img/85f76dd68cbf6da4b5d7312d0ea61055.png)

## Java 中 Lambda 函数的错误处理

本节将介绍如何处理 Java 中 Lambda 函数的错误。观察以下显示相同内容的代码 -

```java
package com.amazonaws.lambda.errorhandling;
import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
public class LambdaFunctionHandler implements RequestHandler<Object, String> {
   @Override
   public String handleRequest(Object input, Context context) {
      throw new RuntimeException("Error from aws lambda");
   }
}
```

请注意，错误详细信息以 `json` 格式显示，并带有 `errorMessage` `Error from AWS Lambda`。此外，`ErrorType` 和 `stackTrace` 提供了有关错误的更多详细信息。

上面给出的代码的输出和相应的日志输出将如下面给出的屏幕截图所示 -

![Java 错误处理](img/2a5ed18094dc79c2606a3cde63a68c09.png)

![错误处理输出](img/864908ae1c1ca36d478fcf8016bba8ad.png)

在本章中，我们将使用 Python 创建一个简单的 AWS Lambda 函数，并详细了解其工作概念。

在继续在 AWS 中创建 Lambda 函数之前，我们需要 AWS 工具包支持 Python。为此，请按照下面给出的步骤并观察随附的相应屏幕截图 -

### 步骤1

登录AWS控制台并创建Lambda函数并选择语言为Python。

![Lambda 函数 Python](img/c24fd9a74ae7a28878bec013a161386c.png)

### 第2步

现在，单击“创建函数”按钮并输入用于在 Python 中创建简单 AWS Lambda 的详细信息。此代码使用 Python 从 Lambda 返回消息 `Hello` ，如下所示 -

![创建Python函数](img/a8c278aeef48193da49ad9dc22ceb9db.png)

### 步骤3

现在，保存更改并测试代码以查看输出。当您使用 UI 中的测试按钮在 AWS 控制台中测试它时，您应该会看到以下输出和日志。

![AWS_console_Python](img/bc3c39f1866864a433d9ab1e01304f10.png)

### 步骤4

现在，您可以在任何编辑器或 Python IDE 中编写代码。在这里，我们使用 Visual Studio Code 来编写代码。您应该稍后压缩该文件并在 AWS 控制台中上传。

![Python 的 IDE。](img/5e8b63e2366110ebed3177a92eb19b22.png)

在这里，我们已经压缩了代码并使用它的 AWS 控制台。

### 步骤5

现在，选择“上传 .ZIP 文件”选项，如下所示 -

![上传文件](img/fe4d6715b0555a5d976dc926c9302cbf.png)

## Python 的处理程序详细信息

请注意，处理程序必须是文件名后跟函数名。在上面的例子中，我们的文件名为 `hellopython.py`，函数名为 `my_handler`；所以处理程序将是 `hellopython.my_handler`。

上传完成并保存更改后，它实际上会在 AWS Lambda 控制台的在线编辑器中显示 zip 文件的详细信息。现在，让我们测试代码以查看输出和日志。

![处理程序详细信息 Python](img/8f77e3eca06c3100938599f7081b4477.png)

现在，让我们使用以下示例代码了解 Lambda 函数的详细信息 -

```python
def my_handler(event, context):
   return "aws lambda in python using zip file"
```

在上面的代码中，函数名称 `my_handler` 有 2 个参数：`event` 和 `context`。

## Python 中的上下文对象

Context 对象提供 Lambda 函数名称、剩余时间（以毫秒为单位）、请求 ID、云监视组名称、超时详细信息等详细信息。
上下文对象上可用的方法和属性如下表所示：

| 序号 | 方法名称和描述 |
| :--- | :--- |
| 1 | `get_remaining_time_in_millis()` 此方法给出 lambda 函数终止该函数之前的剩余时间（以毫秒为单位） |

| 序号 | 属性及描述 |
| :--- | :--- |
| 1 | `函数名` 这给出了 aws lambda 函数名称 |
| 2 | `函数版本` 这给出了 aws lambda 函数执行的版本 |
| 3 | `调用函数_arn` 这将提供 ARN 详细信息。 |
| 4 | `内存限制in_mb` 这显示了创建 lambda 函数时添加的内存限制 |
| 5 | `aws_请求_id` 这给出了 aws 请求 ID。 |
| 6 | `og_组_名称` 这将给出 cloudwatch 组的名称 |
| 7 | `日志流名称` 这将给出写入日志的 cloudwatch 日志流名称。 |
| 8 | `身份` 这将提供与 aws mobile sdk 一起使用时有关 amazon cognito 身份提供商的详细信息。详细信息如下：<br>* `身份.cognito_identity_id`<br>* `身份.cognito_identity_pool_id` |
| 9 | `客户端上下文` 这将是与 aws mobile sdk 一起使用时客户端应用程序的详细信息。详细信息如下：<br>* `client_context.client.installation_id`<br>* `client_context.client.app_title`<br>* `client_context.client.app_version_name`<br>* `client_context.client.app_version_code`<br>* `client_context.client.app_package_name`<br>* `client_context.custom` - 它具有来自移动客户端应用程序的自定义值的字典<br>* `client_context.env` - 它包含来自 AWS Mobile SDK 的环境详细信息的字典 |

```
L********
```