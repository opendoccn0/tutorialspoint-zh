# SharePoint - 应用程序

* * *

在本章中，我们将介绍 SharePoint 应用程序。该应用程序模型是用于扩展 SharePoint 的新开发部署和托管模型。作为 SharePoint 2013 中的开发人员，我们可以选择使用解决方案模型（场或沙盒解决方案）或使用应用程序模型。

Microsoft 文档和指南建议您更喜欢应用程序模型而不是解决方案模型，这可能是非常有效的指南。但是，您必须考虑应用程序模型，它是 SharePoint 2013 的重要补充，而解决方案模型自 SharePoint 2007 以来就已存在。

因此，使用解决方案模型进行开发的知识库明显优于开发应用程序的知识库的当前状态。

应用程序出现的时间还不够长，人们无法利用它来分享他们在现实世界中的体验。我认为了解应用程序模型及其优点和缺点非常重要。

## 应用程序特点

应用程序特征如下 -

*   从开发人员的角度来看，第一个也可能是最重要的一点是应用程序中的所有代码都在 SharePoint 服务器外部执行。这意味着代码要么是在用户浏览器中运行的 JavaScript，要么是在某些外部服务器上运行的代码。

*   由于所有代码都在 SharePoint 外部运行，因此与 SharePoint 的通信是通过 Web 服务完成的，这意味着您正在使用客户端对象模型或 REST API。

*   在任何情况下都可以在 SharePoint 应用程序中使用服务器对象模型。

*   完成应用程序的构建后，您可以将其放入公共应用程序商店或本地应用程序目录中。这需要一个审核过程，并且有一些规则，您需要遵循这些规则才能使您的应用程序有资格进入公共应用程序商店。

*   另一种选择是将您的应用程序放入本地应用程序目录中，该目录只是您的 Web 应用程序中的一个网站集，已由管理中心配置为应用程序目录。

*   将应用程序部署到目录存储后，具有网站集所有者权限的用户可以将其安装在 SharePoint 网站中。

## 应用程序类型

您可以构建不同类型的应用程序，如下所示 -

### SharePoint 托管应用程序

第一个是 SharePoint 托管应用程序。顾名思义，此类应用程序托管在您的 SharePoint 场中。

重要特点是 -

*   它托管在其安装站点的子站点中，并且该子站点的大部分Behave与其他站点一样。

*   它可以包含列表、库、页面、内容类型等。

*   构建 SharePoint 托管应用程序的基础知识与构建 SharePoint 解决方案的基础知识类似。

    *   我们有一个特点。

    *   我们可以向该功能添加元素，这些元素是使用 CAML 定义的。

    *   对于许多元素，我们在 Visual Studio 中都有设计师。

    *   我们可以添加网站页面。

    *   我们可以将服务器控件添加到这些站点页面。

    *   我们无法在这些网站页面中添加代码，但我们可以添加 JavaScript 代码。

    *   现在，一旦你超越了基础知识，事情就开始变得越来越不相似。

### 云托管应用程序

其他两种类型的应用程序（提供商托管和自动托管）一起归类为云托管应用程序。重要特点是 -

*   这些应用程序位于 SharePoint 外部的网站中。

*   提供商托管和自动托管之间的最大区别在于谁将创建和管理这个外部站点 -

    *   在提供商托管的应用程序中，即您或您的组织。

    *   在自动托管应用程序中，那就是 Microsoft。

*   构建云托管应用程序与构建任何其他网站相同。

*   如果您是 .NET 开发人员，您可能正在使用 MVC 或 Web 窗体。但是，您并不限于这些技术。您可以使用任何您想要的网络技术构建云托管应用程序。当您完成应用程序的构建后，在提供商托管的场景中，您将像部署任何其他网站一样将应用程序部署到您的网站。

*   在自动托管方案中，您使用 Visual Studio 创建应用程序包。它是一个相当于解决方案包的应用程序，然后您可以将其上传到 SharePoint Online 和网站。如有必要，将为您配置数据库来托管您的应用程序。

*   自动托管应用程序只能与 SharePoint Online 一起使用，本地场不支持它们。

这是我们在应用程序模型章节中已经介绍过的相同示例。

让我们通过打开 Visual Studio 并选择“文件”→“新建”→“项目”菜单选项来查看 SharePoint 托管应用程序的简单示例。

**步骤 1** - 打开 Visual Studio 并选择**“文件”→“新建”→“项目”菜单**。

![项目菜单](img/b0c673813814a250de8217a2413cc9c8.png)

**步骤 2** - 在左侧窗格中选择**Templates → Visual C# → Office/SharePoint**，然后在中间窗格中选择**App for SharePoint**。

在“名称”字段中输入名称，单击“确定”，您将看到以下对话框。

![SharePoint 应用程序](img/cf108b59c93adc49d9a12d69a6fcfa89.png)

在新的 SharePoint 应用程序中，我们需要添加要调试的 SharePoint 站点 URL，然后选择 SharePoint 托管模型作为托管 SharePoint 应用程序的方式。

**步骤 3** - 转到 SharePoint 管理中心并复制 SharePoint URL。

![SharePoint 网址](img/e73a16128d46403fa9f0850b21314121.png)

**步骤 4** - 将 URL 粘贴到**“SharePoint 的新建应用**程序”对话框中，如下所示。

![SharePoint 的新应用程序](img/89bafee30d62e2fdc58d7cf0cf377657.png)

**步骤 5** - 单击**“下一步”**，它将打开**“连接到 SharePoint”**对话框，我们需要在其中登录。

![连接到 SharePoint](img/86393fe92a7953f51bbd53a53388442a.png)

**步骤 6** - 输入您的凭据并单击**“登录”**按钮。成功登录到 SharePoint 站点后，您将看到以下对话框 -

![登入](img/b88e225e5bf10fcaddde510451dee8f2.png)

**步骤 7** - 单击**“完成”**。创建项目后，单击解决方案资源管理器中的**AppMenifest.xml**文件。

![AppMenifest.xml](img/466b036ca6dbbe71123551dfeeb002ea.png)

**步骤 8** - 单击**“权限”**选项卡。将打开“范围”下拉列表。

![权限选项卡](img/6bbd0e37eefb16d0818f69e9c3425799.png)

**步骤 9** - 在范围下拉列表中，选择**Web**，这是您正在配置的权限范围。在“权限”下拉列表中，选择“读取”，这是您正在配置的权限类型。

![选择网页](img/9ecd15752987b853776ea7192c47368c.png)

**步骤 10** - 打开 Default.aspx 文件并将其替换为以下代码。

```
<%-- The following 4 lines are ASP.NET directives needed when 
   using SharePoint components --%>

<%@ Page Inherits = "Microsoft.SharePoint.WebPartPages.WebPartPage,
   Microsoft.SharePoint, Version = 15.0.0.0, Culture = neutral,
   PublicKeyToken = 71e9bce111e9429c" MasterPageFile = "~masterurl/default.master"
   Language = "C#" %>

<%@ Register TagPrefix = "Utilities" Namespace = "Microsoft.SharePoint.Utilities"
   Assembly = "Microsoft.SharePoint, Version = 15.0.0.0, Culture = neutral,
   PublicKeyToken = 71e9bce111e9429c" %>

<%@ Register TagPrefix = "WebPartPages"
   Namespace = "Microsoft.SharePoint.WebPartPages" Assembly = "Microsoft.SharePoint,
   Version = 15.0.0.0, Culture = neutral, PublicKeyToken = 71e9bce111e9429c" %>

<%@ Register TagPrefix = "SharePoint"
   Namespace = "Microsoft.SharePoint.WebControls" Assembly = "Microsoft.SharePoint,
   Version = 15.0.0.0, Culture = neutral, PublicKeyToken = 71e9bce111e9429c" %>

<%-- The markup and script in the following Content element 
   will be placed in the <head> of the page --%>

<asp:Content ID = "Content1" ContentPlaceHolderID = "PlaceHolderAdditionalPageHead" 
   runat = "server">
   <script type = "text/javascript" src = "../Scripts/jquery- 1.6.2.min.js"></script>
   <link rel = "Stylesheet" type = "text/css" href = "../Content/App.css" />
   <script type = "text/javascript" src = "../Scripts/App.js"></script>
</asp:Content>

<asp:Content ID = "Content2" ContentPlaceHolderID = "PlaceHolderMain"
   runat = "server">
   <script type = "text/javascript"> 
      function hello() {
         var currentTime = new Date();
         $get("timeDiv").innerHTML = currentTime.toDateString();
      }
   </script>
   <div id = "timeDiv"></div>
   <input type = "button" value = "Push me!" onclick = "hello();" />
</asp:Content>

```

**步骤 11** - 转到解决方案资源管理器，右键单击项目并选择发布。单击**打包应用程序**按钮。这将构建您的 SharePoint 托管应用程序并准备将其部署到您的 SharePoint 网站。

![打包应用程序](img/a1e1dbccdb7e0a4409fe83b172598f16.png)

您将看到以下文件夹，其中包含 *.app 文件。

![应用程序文件](img/5913fd933cc4aa78e7ec4f3bc474debd.png)

**步骤 12** - 导航到您的 SharePoint 在线站点。

![导航到 SharePoint](img/b7ee0daf87a1f14121917bdb25b2c54e.png)

**步骤 13** - 单击左侧窗格中的**SharePoint 应用程序。**将打开一个新页面。

![SharePoint 应用程序](img/e9a1b92e4f19645884a3d6aea49f3c11.png)

**步骤 14** - 将您的文件拖到此处上传。

![上传文件](img/3b8e7156af507760a14783a74678a935.png)

文件上传后，您将看到以下页面 -

![上传的文件选项卡](img/d12aade8f3057e8d12a394eefc4e10a7.png)

**步骤 15** - 单击左侧窗格中的选项 -**站点内容。**单击**添加应用程序**图标，如以下屏幕截图所示 -

![网站内容](img/20daa820df17509e125a9671bfdcdcab.png)

将打开一个新页面。

**步骤 16** - 在左侧窗格中选择**您的应用程序 → 从您的组织**，您将看到该应用程序可供安装。单击该应用程序。

![从组织中选择应用程序](img/ce1f80c5f6d02581c7b6082460033407.png)

**步骤 17** - 单击该应用程序时，将打开一个对话框，如以下屏幕截图所示。单击**信任它**。

![对话框](img/30afed66f145bb3a561ad524f20f14c3.png)

**步骤 18** - 您将看到该应用程序已安装。安装完成后，您可以单击该应用程序。

![应用程序已安装](img/8f5ab78a61a5d66038460bbbb8f92561.png)

您将看到以下页面，其中包含一个按钮 -

![页](img/3333ade820e2a5c51040fc2181ece0ad.png)

当您单击**Push me**按钮时，它将显示当前日期。

![按我按钮](img/a9adbb29b5837f7b36b5eeb6f3bd0f8e.png)

## 自动托管

让我们通过创建一个新项目来看看**Autohosted**的简单示例。

**步骤 1** - 选择**“SharePoint 2013 应用程序”**，然后单击**“确定”**。

![SharePoint 2013 应用程序](img/92fdcf400340cc0d9ab6fa74ebd24bbc.png)

**步骤 2** - 选择自动托管。

![选择自动托管](img/ee4284d34926ef68c1dbb2d3f251ade4.png)

**步骤 3** - 选择 ASP.NET MVC Web 应用程序并单击完成。

![ASP.NET MVC Web 应用程序](img/11b5b41e21c9604a7b43853c2fbacc54.png)

创建项目后，发布您的应用程序。其余步骤与针对 SharePoint 托管选项给出的步骤相同。