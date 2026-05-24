# MuleSoft - 创建第一个 Mule 应用程序

* * *

在本章中，我们将在 MuleSoft 的 Anypoint Studio 中创建第一个 Mule 应用程序。为了创建它，首先我们需要启动 Anypoint Studio。

## 启动 Anypoint Studio

单击 Anypoint Studio 启动它。如果您是第一次启动它，那么您将看到以下窗口 -

![启动 Anypoint Studio](img/1b32d55e1843de8b99c3863ef4d7f1ea.png)

## Anypoint Studio的用户界面

单击“转到工作区”按钮后，它将引导您进入 Anypoint Studio 的用户界面，如下所示 -

![Anypoint Studio的用户界面](img/865c7da61d6636aba8c6ccee8e2a5113.png)

## 创建 Mule 应用程序的步骤

为了创建您的 Mule 应用程序，请按照以下步骤操作 -

### 创建新项目

创建 Mule 应用程序的第一步是创建一个新项目。可以通过路径**FILE → NEW → Mule Project**来完成，如下所示 -

![创建 Mule 应用程序的步骤](img/b2821ed41b37878159c928a3451cd278.png)

### 命名项目

如上所述，单击新的 Mule 项目后，它将打开一个新窗口，询问项目名称和其他规格。指定项目名称“ **TestAPP1** ”，然后单击“完成”按钮。

![命名项目](img/f5cd4639d5737c6b2a4801c88731b4cf.png)

单击 Finish 按钮后，它将打开为您的 MuleProject 构建的工作区，即**'TestAPP1'**。您可以看到上一章中描述的所有**编辑器**和**视图。**

![测试APP1](img/3986b8a980caebadf5380ff888789cae.png)

### 配置连接器

在这里，我们将为 HTTP Listener 构建一个简单的 Mule 应用程序。为此，我们需要将 HTTP Listener 连接器从 Mule Palette 拖放到工作区，如下所示 -

![配置连接器](img/8d0d9f59bb9a97c8602bd3d4c1944757.png)

现在，我们需要配置它。单击基本设置下连接器配置后的绿色 + 符号，如上所示。

![HTTP 侦听器配置](img/a3b29ef8deb64f0798eef9dce78e36fc.png)

单击“确定”后，您将返回 HTTP Listener 属性页面。现在我们需要在“常规”选项卡下提供路径。在此特定示例中，我们提供了**/FirstAPP**作为路径名。

![第一个应用程序路径名称](img/8854b16dd788a1b567243d0fab9d08f2.png)

### 配置设置有效负载连接器

现在，我们需要一个设置有效负载连接器。我们还需要在“设置”选项卡下给出其值，如下所示 -

![有效负载连接器](img/b9dfb817a252bd52f5f0d8c12fda8bdb.png)

**这是我的第一个 Mule 应用程序**，是本示例中提供的名称。

### 运行 Mule 应用程序

现在，保存并单击“**作为 Mule 应用程序运行”**，如下所示 -

![作为 Mule 应用程序运行](img/62e291e14b876c1064068a9c0fce8e13.png)

我们可以在部署应用程序的控制台下检查它，如下所示 -

![第一个骡子应用程序](img/529bdf7771e61e8a9c200eaed7052f6c.png)

它表明您已经成功构建了您的第一个 Mule 应用程序。

## 验证 Mule 应用程序

现在，我们需要测试我们的应用程序是否正在运行。**转到 POSTMAN**（一个 Chrome 应用程序）并输入 URL：**http://localhost:8081**。它显示了我们在构建 Mule 应用程序时提供的消息，如下所示 -

![验证 Mule 应用程序](img/bd32d6c4d7e1929ef7ce5d6dbd24762e.png)