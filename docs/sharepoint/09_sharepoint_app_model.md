# SharePoint - 应用程序模型

* * *

在本章中，我们将介绍 SharePoint 部署应用程序模型。由于 SharePoint 正在转向云，因此以下部署模型可用于使用 SharePoint 应用程序 -

*   SharePoint 托管
*   自动托管

## SharePoint 托管的应用程序

SharePoint 托管的部署类型代表一种将客户端轻量级应用程序部署到 SharePoint 的方法。将 SharePoint 托管应用程序视为没有服务器端代码的应用程序的最简单方法。

SharePoint 托管应用程序的主要功能是 -

*   它是一个由驻留在 SharePoint 上的静态应用程序文件或页面（例如支持客户端编码的 HTML 和 JavaScript 文件）组成的应用程序。

*   当用户访问 SharePoint 托管的应用程序时，他们将被重定向到包含您的应用程序的页面。

*   SharePoint 托管的部署类型适用于轻量级应用程序，例如品牌列表视图、媒体应用程序或天气应用程序。

*   如果您决定利用 SharePoint 托管的部署模型，那么您将只能使用不在服务器上运行的代码。

*   您可以将 Silverlight 与 SharePoint 结合使用，并利用 HTML 和 JavaScript。

让我们看一下 SharePoint 托管应用程序的一个简单示例。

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

**自动托管**部署模型与以前的 SharePoint 应用程序有很大不同。在此模型中，您为 SharePoint 构建应用程序，但代码在后台无缝部署到 Windows Azure，因此 SharePoint 会自动为您创建云托管应用程序。

重要的特点是 -

*   它看起来像是在 SharePoint 上运行，但在后台，它实际上部署到特殊的 Office 365 Windows Azure 实例，并在 SharePoint 中注册为经过身份验证和授权的应用程序。

*   通过自动托管部署模型，您无法完全访问 Windows Azure 平台的整个平台功能，但您确实有足够的平台来构建一些有趣的应用程序。

让我们通过创建一个新项目来看看 Autohosted 的简单示例。

**步骤 1** - 选择**“SharePoint 2013 应用程序”**，然后单击**“确定”**。

![SharePoint 2013 应用程序](img/92fdcf400340cc0d9ab6fa74ebd24bbc.png)

将打开一个新对话框。

**步骤 2** - 选择**Autohosted**并单击**Next**。

![选择自动托管](img/ee4284d34926ef68c1dbb2d3f251ade4.png)

**步骤 3** - 将打开一个新对话框。选择**ASP.NET MVC Web 应用程序**并单击**完成**。

![ASP.NET MVC Web 应用程序](img/11b5b41e21c9604a7b43853c2fbacc54.png)

创建项目后，发布您的应用程序。其余步骤与针对 SharePoint 托管选项给出的步骤相同。