# 创建 Xamarin.Forms 项目

* * *

在本章中，我们将讨论如何使用我们创建并发布到私有 NuGet 源的 NuGet 包。因此，首先我们将创建一个 Xamarin.Forms 项目。我们首先需要了解什么是Xamarin.Forms。

*   Xamarin.Forms 是一个允许开发人员快速创建跨平台用户界面的框架。

*   Xamarin.Forms 是一个跨平台、本机支持的 ​​UI 工具包抽象，允许开发人员轻松创建可在 Android、iOS、Windows 和 Windows Phone 之间共享的用户界面。

*   用户界面是使用目标平台的本机控件呈现的，允许 Xamarin.Forms 应用程序为每个平台保留适当的外观。

要启动 Xamarin.Forms，我们需要 Visual Studio 2015 中的一些附加功能。让我们修改您的 Visual Studio 2015 并确保选择以下跨平台移动开发选项。

![跨平台](img/46693c482b8a382e7c74e4758edaaa10.png)

安装完成后，让我们通过选择**“工具”→“选项...”来更新 Xamarin。**

![工具](img/b1a48f9e32aaba672f4c9102bb3779cc.png)

向下滚动并展开左侧窗格中的 Xamarin，然后选择**“其他”**。在对话框的右上角，单击**“立即检查”**以查看是否有可用更新。

![现在检查](img/5ce00e527c1b8bbb210dc7cf5d26ba86.png)

您可以看到有更新可用，让我们单击**“下载”**按钮开始下载。下载完成后，您将收到安装更新的通知。

现在让我们再次打开 Visual Studio 并选择“**文件”→“新建”→“项目...”**菜单选项。

![更新](img/c7e0d28a7e3dda6b426cc9cb1ae09699.png)

在左侧窗格中，选择**Visual C# → Cross-Platform**模板，然后在中间窗格中选择**Blank Xaml App (Xamarin.Forms Portable)**。在“名称”字段中输入名称，然后单击“确定”。

![空白 Xaml 应用程序](img/5b5ba2609abad4a4528a48327d5f684e.png)

选择目标版本和最低版本，然后单击“确定”。

![目标版本](img/6b70d8e75f90daa72a64b3540fbcb054.png)

你会看到一系列的项目；在顶部，我们有 PCL 库，它将在 Android、iOS、UWP、Windows 8.1 和 Windows Phone 8.1 等所有平台之间共享。

在这里，我们将重点关注 PCL 库，并在这里带来一些代码。让我们扩展一下代码。

![展开代码](img/e4915c34780fad469df54d1e34895149.png)

在此 Xamarin.Forms 模板中，您可以看到通用 App.xaml 和 MainPage.xaml，使用跨这些平台工作的 Xamarin.Forms XAML 框架。

我们需要导入代码，还需要我们在上一章中设置的私有 NuGet feed。

现在让我们打开 NuGet 包管理器。单击“包源”下拉列表旁边的滚轮。

![来源](img/40e7ca67391a911bc4dca3a4c16a1b75.png)

我们需要在此处添加我们的私人提要，让我们单击加**号 (+) 按钮**。

![加](img/9e3eed65c953b0b1758691eca3c26d3a.png)

![加号按钮](img/908cb881da5b798b49cf81fc478d64ff.png)

**您将看到“可用包源”**部分中添加了另一个复选框，让我们指定名称和源路径，然后单击**“确定”**。

![源路径](img/f055996be5cd475008dcd6754713be5d.png)

现在让我们转到“浏览”选项卡并从“包源”下拉列表中选择“PrivateSource”，您将看到 StringLibrary NuGet 包。选择 StringLibrary 并单击**“安装”**。

![选择字符串库](img/ea13800782d4205181e4e6dc75af4c7f.png)

单击“确定”，您将看到一个错误。

![错误](img/877ea62d7fd74869f694a9da6ca23957.png)

我们无法将库与 .NETPortable 配置文件版本 259 一起使用，我们将在下一章中修复此错误。

![定影](img/9cfded72767750064750d2b292efa34c.png)