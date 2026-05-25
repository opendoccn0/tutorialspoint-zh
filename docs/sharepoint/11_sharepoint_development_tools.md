# SharePoint - 开发工具

* * *

在本章中，我们将介绍 SharePoint 的不同“开发”级别。每个级别都以某种方式为 SharePoint 网站的最终用户提供服务。您可以将此频谱分为以下几部分 -

*   **最终用户**- 使用该平台作为应用程序平台的人。

*   **高级用户**- 创建和管理（也许还有品牌）网站的人。

*   **设计师**——为网站打造品牌并打造用户体验。

*   **开发人员**- 构建和部署应用程序的人。

从开发人员到最终用户，一系列人员都与 SharePoint 进行交互。如下图所示

![发展](img/10a250124c12d5f3589d135aea011e3a.png)

## 站点设置

站点设置是 SharePoint 的主要部分之一。我们需要熟悉它，这一点非常重要。

**步骤 1** - 要访问“站点设置”页面，请单击**SharePoint 管理中心**中的**“用户配置文件”**。**单击“我的网站设置”下的“设置我的网站**”选项。

****![站点设置页面](img/e38c8e6b2305c1f1d00a0a9314aeedeb.png)

将打开以下页面。

![设置页面](img/077df1dbf391e69f98fa7fbe348f01ed.png)

您将在此页面上找到您网站的大部分配置，例如 -

*   更改您网站的主题。
*   激活功能。
*   管理权限。

**步骤 2** - 设置中也提供了一些设置选项。因此，单击左侧窗格中的“设置”。

![设置](img/6d4683e325c97203931cf977e0bd543c.png)

请注意，“站点设置”页面的核心功能分为主要类别。例如，您可以在“用户和权限”类别、Web 设计器库中的主题等中使用大多数安全设置。

## 添加 HTML 页面

编辑体验范围从格式化文本到添加图像或多媒体。您可以通过直接在 SharePoint 网站中嵌入 HTML 来深入了解代码。

这个任务感觉更像是开发，所以让我们看一个添加 HTML 页面的简单示例。

**步骤 1** - 打开您的 SharePoint 网站并导航到该网站的主页。在“页面”选项卡上，单击“编辑”菜单选项。

![SharePoint 网站](img/e67048ee639a9362af480bdb723d3fbc.png)

**步骤 2** - 在“插入”选项卡上，单击“嵌入代码”选项。

![插入标签](img/b15e3e93313bddfc841321b31178b415.png)

将打开以下对话框 -

![对话框](img/243b88c960d287d8fd497109ec5b893d.png)

**步骤 3** - 将一些 HTML 代码添加到代码字段中，如下所示 -

![HTML 代码](img/ea24a2fa26ded3813739090bfb85ced1.png)

**步骤 4** - 单击**“插入”**，您将看到 HTML 片段已插入。

![插入](img/c8bf083717916a2ed0f197d139132ba7.png)

**步骤 5** - 单击**“保存”**。

![单击“保存”](img/dd67e06c16714abef04d1edbcf28b917.png)

您可以看到 HTML 代码已插入到您的 SharePoint 网站中。

## 添加媒体文件

要将媒体播放器应用程序添加到您的 SharePoint 网站，请打开您的 SharePoint 网站并导航到该网站的主页。

**步骤 1** - 在“页面”选项卡上，单击“编辑”菜单选项。

![编辑菜单](img/e16d83a0556ed1e2113803d183d054df.png)

**步骤 2** - 选择 Web 部件选项。

![Web 部件选项](img/ef59de45676d3c5cdea87be2d9f1267f.png)

**步骤 3 - 从****类别**中选择媒体和内容，然后从部件部分选择**带有部件的媒体。**单击**“添加”**。

![带有零件的媒体](img/f71e79ca91d130c480a237748d7b209d.png)

**步骤 4** - 保存页面，您将看到以下页面，其中包含媒体文件。

![媒体文件](img/51ff10088bfb3cfb30b918ee3fd75bf5.png)

## SharePoint 设计师

许多开发人员不喜欢使用 SharePoint Designer 作为开发 SharePoint 网站的工具。然而，关键是 SharePoint Designer 工具可以使某些开发任务变得更容易。

重要的特点是 -

*   SharePoint Designer 可用于 SharePoint 的各种设计器功能，包括创建和编辑网站、页面、列表和内容类型。

*   SharePoint Designer 对于创建基于规则的声明性工作流也很有用，然后可以将其导入到 Visual Studio 中以进行更深层次的自定义。

*   可以从[https://www.microsoft.com/en-pk/download/details.aspx?id=35491下载并安装它](https://www.microsoft.com/en-pk/download/details.aspx?id=35491)

*   首次打开 SharePoint Designer 时，您需要向其提供 SharePoint 网站的 URL 并以提升的用户身份进行身份验证。

*   SharePoint Designer 继承标准 SharePoint 权限。

*   在 SharePoint Designer 中打开网站后，会显示许多可导航选项和有关网站的一些信息，例如网站元数据、权限、子网站等。

因此，让我们使用 SharePoint Designer，但首先我们需要通过打开 SharePoint 网站来使用 Office 365 设置 SharePoint Designer。

**步骤 1** - 打开 SharePoint 网站。

![打开 SharePoint 网站](img/5cc9f88710a2c48c4dfcc2e6a89b9947.png)

**步骤 2** - 选择 Office 365 设置菜单选项。在左侧窗格中选择“设置”，然后在中间窗格中选择软件。

![Office 365 设置](img/f6694040c33355539c88fbf670e3c953.png)

**步骤 3** -在左侧窗格中选择**“工具和加载项” ，您将看到不同的选项。**最后您将看到 SharePoint Designer 选项，单击链接。

![工具和插件](img/77430ea5d94ed3188a09a84385ac9712.png)

**步骤 4** - 安装后打开 SharePoint Designer。单击**“打开站点**”选项。

![开放网站](img/7b24dcb1c2f5e18cb90dc8891eda9dbf.png)

**步骤 5** - 指定 SharePoint 站点的 URL，然后单击“打开”。

![指定网址](img/886af83667160a858e8e29207d4448df.png)

**步骤 6** - SharePoint Designer 站点打开后，您将看到不同的选项可用。

![SharePoint 设计器网站](img/970ff68c7d50979be4ccfa98fa6d0186.png)

**步骤 7** - 单击功能区上的 SharePoint 列表，然后从菜单中选择任务。

![SharePoint 列表](img/494a8fa8414d629bb1310806725db4b0.png)

**步骤 8** - 将打开一个新对话框。指定名称和描述，然后单击“确定”。

![新建对话框](img/8435a3d6eee56364837eddb20e30c4ff.png)

**步骤 9** - 让我们使用门户访问同一站点，您将在站点中看到待办事项列表。

![待办事项清单](img/de3ce02167f50e00d44c09a66fd46e95.png)

## Visual Studio 和 Expression Blend

您还可以使用**Visual Studio**和**Blend**将一些内容添加到 SharePoint 网站。Visual Studio 提供了许多功能来帮助在 SharePoint 中开发应用程序；详细地熟悉它们是有帮助的。

让我们通过打开 Visual Studio 看一下 SharePoint 托管应用程序的简单示例。选择**文件→新建→项目**选项。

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

**步骤 9** - 在范围下拉列表中，选择**Web**，这是您正在配置的权限范围。在“权限”下拉列表中，选择**“读取”**，这是您正在配置的权限类型。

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

<asp:Content ID = "Content2" ContentPlaceHolderID = "PlaceHolderMain" runat = "server">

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

![按我按钮](img/a9adbb29b5837f7b36b5eeb6f3bd0f8e.png)****