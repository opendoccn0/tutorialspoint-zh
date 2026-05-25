# Windows 10 开发 - 云服务

* * *

作为开发人员，您可能需要桌面上可用的数据以外的数据。云服务可以帮助您访问该数据。本章让您更好地了解您可能需要的云服务。

微软提供了一个云计算平台和基础设施，称为**Microsoft Azure**，您可以在其中构建、部署和管理所有应用程序和服务。

Azure 于 2010 年 2 月 1 日首次发布，当时名为 Windows Azure。后来于 2014 年 3 月 25 日更名为 Microsoft Azure。

它提供**PaaS 和 IaaS**服务，并支持许多不同的编程语言、工具和框架，包括 Microsoft 特定的和第三方软件和系统。

微软在Windows 10中升级了云服务。微软帐户集成是在Windows 8中引入的，尽管**OneDrive**自2007年就已经存在。对于Windows 10，这两项服务都进行了更新，增加了集成度并增加了新功能，吸引了更多用户。

## 微软帐户

您可以通过 Microsoft 帐户使用 Microsoft 的 Azure 云产品。当然，它不是免费的，但您可以免费试用 30 天。

当您首次设置运行 Windows 10 的计算机并使用 Microsoft 帐户登录时，您可以使用同一帐户进行 Microsoft Azure 订阅。要注册 Microsoft Azure，请单击此处[https://azure.microsoft.com/。](https://azure.microsoft.com/)

订阅 Microsoft Azure 后，请访问 Azure 门户[https://portal.azure.com/](https://portal.azure.com/)。您将看到以下页面。

![微软Azure](img/3a9640a65190ba2d486e19d3d045e8f9.png)

您可以存储在数据库中，使用虚拟机等。您还可以构建和托管移动应用程序的后端。

让我们按照下面提到的步骤通过一个例子来尝试一下。

*   单击左侧窗格中的**“新建”选项。**

![新的微软Azure](img/4cdc8080a21c434f5b4e3840245e56f2.png)

*   选择**“Web + Mobile”>“移动应用程序”**，然后为您的 Web 应用程序命名。

![移动应用](img/819233c9578303d8ee47f17eb8e2d53e.png)

*   提交和部署您的应用程序需要一些时间。此过程完成后，您将看到以下页面。在这里，您可以选择不同类型的移动应用程序，例如 Windows(C#)、iOS Android 等。

![选择移动应用程序](img/4ca043c0e621b225e5dd1b7b72e184c6.png)

*   由于我们讨论的是Windows 10，因此选择Windows（C#），这将打开以下页面。

![选择窗口](img/99716b146a8606b5cee0d6a6a537a8f9.png)

*   在这里，您可以看到两个下载选项。这些是示例项目，您只需下载并在 Visual Studio 中构建，然后就可以轻松发布到 Microsoft Azure。

*   让我们下载第一个，这是一个服务器项目。它是一个 zip 文件。

*   下载完成后，解压缩并在 Visual Studio 中打开。

*   现在，构建这个应用程序。如果列出一些错误，则重新构建。

*   运行应用程序。您将看到以下网页，该网页现在位于本地主机上。

![运行应用程序](img/d927eff21bf07781f1ac9da40893de9b.png)

*   现在要在云上托管此应用程序，请右键单击**“解决方案浏览”**中的**“项目”**选项，如下所示。

**![项目选择](img/c6f438ceb58a809987f52761f1b81648.png)

*   从菜单中选择**发布选项。**您将看到以下对话框。

![发布选项](img/000d8cb20f8c9c43b1a2a079f882bf18.png)

*   选择第一个选项 - **Microsoft Azure Web Apps**。将打开以下对话框。

![微软Azure网络应用](img/b89f4ecd4c8e8f645a290574c065083a.png)

*   现在，单击菜单中的**“添加帐户”选项以添加 Microsoft Azure 帐户。**

![添加 Microsoft Azure 帐户](img/a833b5e91bf720d4cfe2bac0592c6a74.png)

*   指定您的凭据并单击**“登录”**。将打开以下对话窗口。

*   登录后，从菜单“**现有 Web 应用程序”**中选择您的应用程序，然后单击**“确定”**。

![现有的网络应用程序](img/da731ad6da57fb3ecc3ed88aa81160bb.png)

*   下面显示的对话框显示与您的应用程序相关的一些信息，例如名称、服务器名称、URL 等。

![UWP 云演示](img/72e2e643827a614196eb08a32da0199a.png)

*   现在，单击**“验证连接”**按钮。验证后，单击**“发布”**按钮，您将看到您的应用程序现在托管在**Microsoft Azure**上。

![验证连接](img/1c63094727ab8dff8f22ff5cafedbdd1.png)**