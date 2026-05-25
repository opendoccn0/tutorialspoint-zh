# .NET Core - 元包

* * *

在本章中，我们将讨论控制台应用程序和 UWP 应用程序之间的引用。如果您查看控制台应用程序的解决方案资源管理器中的引用，您将看到如下所示的 .NETCoreApp。

![控制台应用程序](img/6e84353a5d7af8dc451d28a2df293c63.png)

.NETCoreApp是一个针对.NET Core应用程序的新框架。现在，如果您查看 UWP 应用程序的参考，它看起来会有点不同，如下所示。

![超应用程序应用程序](img/4acbe499ae0c22ae210c35e9de2846ae.png)

*   造成这种情况的主要原因是因为在 UWP 中我们有 *.csproj，因此我们回到了旧的引用样式，并且我们只能针对此项目类型的一个框架。

*   但参考文献是相似的。现在可以看到，在 UWP 应用程序中，Miscrosoft.NETCore.UniversalWindowsPlatform NuGet 包引用类似于控制台应用程序中的 Microsoft.NETCore.App NuGet 引用。

*   Miscrosoft.NETCore.UniversalWindowsPlatform 和 Microsoft.NETCore.App 都是元包，这意味着它们由其他包组成。

*   在控制台应用程序中，我们可以深入查看 Microsoft.NETCore.App 内的其他包，但我们无法在解决方案资源管理器中执行相同的 Miscrosoft.NETCore.UniversalWindowsPlatform 操作。

*   但是，我们可以使用另一个工具 NuGet Package Explorer 来查看这一点。现在让我们在浏览器中打开此网址 - [https://npe.codeplex.com/downloads/get/clickOnce/NuGetPackageExplorer.application](https://npe.codeplex.com/downloads/get/clickOnce/NuGetPackageExplorer.application)，您将看到一个小实用程序正在下载。

*   下载完成后，双击该文件。

![打开文件](img/de41e0de4a82ec8bd65c73ff84f1b3d2.png)

*   单击**“安装”**以在 NuGet Package Explorer 上开始安装。

![NuGet 包资源管理器](img/12b0d4b612b6f59c0058c9e1a3566243.png)

*   安装完成后，您将看到以下对话框。

![完成的](img/ae5ddc84a091c1a4eb23bb62e4598b26.png)

*   现在让我们单击“**从在线源打开包”**选项。

![在线饲料](img/dcf431f5e71f5f98028de8df14d3c286.png)

*   默认情况下，它将搜索 nuget.org feed。现在让我们在搜索框中搜索 Microsoft.NETCore.UniversalWindowsPlatform，您将看到 1 个结果，如下所示。

![Nuget 组织提要](img/819c14e17ad507296573824e58ba5624.png)

*   单击**打开**链接，它将打开此元包的顶级依赖项。

![打开链接](img/4ea5656834fb3c66edbcae3e568b88f6.png)

*   现在让我们并排打开 .NETCore 应用程序的 .NETCore 元包和 UWP 应用程序的元包。

![元包](img/d28b44e728b2b27b5543ee22389aca09.png)

*   您现在可以看到每个元包都由不同的包集组成。

*   .NET Core 是 .NET Framework 中可用的类的子集，至少目前是这样，但它正在不断增长，并且将按照 .NET Framework 的基类进行增长。

*   UWP 基于 .NET Core，它是可用于 Windows 应用商店开发的 API 的超集。

由于 .NET Core，我们现在有更多可供开发的 API。