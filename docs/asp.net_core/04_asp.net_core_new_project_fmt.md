# ASP.NET Core - 新项目

在本章中，我们将讨论如何在 Visual Studio 中创建新项目。

安装 Visual Studio 2015 工具后，您可以从“文件” `→“新建项目”`菜单选项开始构建新的 ASP.NET Core 应用程序。

![新项目菜单选项](img/350e1644f167cd19c3398f04b5c1f116.png)

## 选择项目模板

在“新建项目”对话框中，您将看到以下三种不同的 Web 项目模板：

*   `ASP.NET Web 应用程序` - 简单的 ASP.NET 应用程序模板。
*   `ASP.NET Core Web 应用程序 (.NET Core)` - 这将为您启动一个在 .NET Core 框架上运行的跨平台兼容项目。
*   `ASP.NET Core Web 应用程序 (.NET Framework)` - 这将启动一个在 Windows 上的标准 .NET Framework 上运行的新项目。

在左侧窗格中，选择`模板 → Visual C# → Web`，然后在中间窗格中选择 `ASP.NET Core Web 应用程序 (.NET Core)` 模板。我们将此应用程序命名为`FirstAppDemo`，并指定 ASP.NET Core 项目的位置，然后单击“确定”。

![第一个应用程序演示](img/ee506d2a8d1d11f82ec9bd7eaf52768e.png)

## 选择具体模板

在上面的对话框中，您可以从可用的 ASP.NET Core 模板中为 ASP.NET 应用程序选择特定模板。

ASP.NET Core 模板当前包含三种不同的模板。其中，`Web 应用程序模板`将帮助您在文件系统上布置大量文件。这还允许您立即使用 ASP.NET MVC。

在这里，我们将从一个空模板开始。这将帮助我们从头开始构建它。让我们选择空模板，关闭云中的主机，然后单击确定。

![网页应用程序模板](img/460175bad7ecf9b6c65c2063ed8d37b4.png)

## 运行应用程序

Visual Studio 现在将在一段时间内启动该项目。在“解决方案资源管理器”窗口中，您将看到该项目中的所有文件。

让我们运行这个应用程序，您可以通过按 `Ctrl+F5` 或转到“调试”菜单来执行此操作。进入“调试”菜单后，选择`“启动而不调试”`。

![无需调试即可启动](img/964b24ee18a710b7d8fd07e22cd1e328.png)

## 查看结果

该应用程序只能显示 Hello World！它在`localhost:57741`上运行。在窗口系统托盘中，您还可以看到 IIS Express 正在运行。

![本地主机 57741](img/2cc61cd25285a652ef43e36249d55c0b.png)

该网站的名称是`FirstAppDemo`。如果您一直使用该框架的早期版本使用 ASP.NET 进行编程，那么您与 Visual Studio 交互的方式以及 Visual Studio 使用 IIS Express 托管应用程序的方式，所有这些方面都会很熟悉。