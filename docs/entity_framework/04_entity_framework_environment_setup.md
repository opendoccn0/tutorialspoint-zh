# 实体框架 - 环境设置

* * *

## 实体框架 6 中有哪些新增功能？

Framework 具有复杂的 API，可让您对从建模到运行时Behave的所有内容进行精细控制。Entity Framework 5 的一部分位于 .NET 内部。它的另一部分位于使用 NuGet 分发的附加程序集中。

*   实体框架的核心功能内置于.NET Framework 中。

*   Code First 支持允许实体框架使用类代替可视模型，并且 NuGet 包中提供了一种与 EF 交互的更轻量级 API。

*   核心是提供查询、更改跟踪以及从查询到 SQL 查询以及从数据返回到对象的所有转换。

*   您可以将 EF 5 NuGet 包与 .NET 4 和 .NET 4.5 一起使用。

*   一大混乱点 - .NET 4.5 在核心实体框架 API 中添加了对枚举和空间数据的支持，这意味着如果您将 EF 5 与 .NET 4 一起使用，您将无法获得这些新功能。只有将 EF5 与 .NET 4.5 结合使用时才能获得它们。

![框架6](img/7e11f6502a84da84fe5b93bd08561f12.png)

现在让我们看一下 Entity Framework 6。Entity Framework 6 中 .NET 内部的核心 API 现在是 NuGet 包的一部分。

![实体框架6](img/aba36786dbb5f669dd00716fe1e89f27.png)

这意味着 -

*   所有实体框架都位于这个由 NuGet 分发的程序集中

*   您不会依赖 .NET 来提供特定功能，例如实体框架枚举支持和特殊数据支持。

*   您将看到 EF6 的功能之一是它支持 .NET 4 的枚举和空间数据

要开始使用实体框架，您需要安装以下开发工具 -

*   Visual Studio 2013 或更高版本
*   SQL Server 2012 或更高版本
*   来自 NuGet 包的实体框架更新

Microsoft 提供了 Visual Studio 的免费版本，其中也包含 SQL Server，可以从[www.visualstudio.com](https://www.visualstudio.com/downloads/download-visual-studio-vs/)下载。

## 安装

**步骤 1** - 下载完成后，运行安装程序。将显示以下对话框。

![视觉工作室安装程序](img/47ae69c61f35a8629e62689dd641b5c6.png)

**步骤 2** - 单击“安装”按钮，它将开始安装过程。

![安装过程](img/f73084dcf87e9782cf15d81da17f35cd.png)

**步骤 3** - 安装过程成功完成后，您将看到以下对话框。如果需要，关闭此对话框并重新启动计算机。

![设置完成](img/c5e37494e2b3c0d7cf18a31abb0f33e5.png)

**步骤 4** - 从开始菜单打开 Visual Studio，这将打开以下对话框。第一次准备需要一段时间。

![视觉工作室](img/12662ebd5329fe7113daa85245bf5227.png)

**步骤 5** - 完成所有操作后，您将看到 Visual studio 的主窗口。

![主窗口](img/105c6c83576851408d2db5c9786bf45b.png)

让我们从文件→新建→项目创建一个新项目

![新项目](img/35b52d0194f6c79bfc9e6282f1004b1c.png)

**步骤 1** - 选择控制台应用程序并单击“确定”按钮。

**步骤 2** - 在解决方案资源管理器中，右键单击您的项目。

![控制台应用程序](img/8f9e66a822eddf5036ee9f014d2ac9a3.png)

**步骤 3** - 选择管理 NuGet 包，如上图所示，这将在 Visual Studio 中打开以下窗口。

![视觉工作室1](img/11da311bb598551db5c2cf51cd0db904.png)

**步骤 4** - 搜索实体框架并按安装按钮安装最新版本。

![预览](img/82f7ba9a8fef7cff92ec4418719ead79.png)

**步骤 5** - 单击“确定”。安装完成后，您将在输出窗口中看到以下消息。

![输出窗口](img/34143634051a1deddeb36e50028f45eb.png)

您现在可以开始申请了。