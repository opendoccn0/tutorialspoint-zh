# .NET Core - 模块化

* * *

构建和实现模块化应用程序是.NET Core的另一个考虑因素。您的应用程序现在可以只安装所需的内容，而无需安装整个 .NET Framework。让我们去视觉工作室看看模块化。

这是解决方案资源管理器中的简单 .NET Core 应用程序。让我们展开引用，您将看到对 .NETCoreApp 的引用

![.Net核心应用程序](img/ae0ca7defab3151f64a241dcfa564ba2.png)

在 .NETCoreApp 中，您将看到对 NuGet 的包引用；让我们扩展它。

![努格特](img/678596b97a144704be886e2f0c252ff3.png)

您将看到整个系列的 NuGet 包参考。如果您曾经使用过 .NET Framework，那么其中许多命名空间将会看起来很熟悉，因为您已经习惯了在 .NET Framework 中使用它。

.NET Framework 被分成许多不同的部分并用 CoreFx 重新实现；这些作品作为单独的包装进一步分发。

![框架](img/1040b784c32e049b722b9a2c660a91c6.png)

*   现在，如果您展开 NETStandard.Library，您将看到其他引用。您甚至会注意到我们在此应用程序中使用的 System.Console。

*   现在，您不必引入 .NET Framework 中的所有内容，而只需引入应用程序所需的内容即可。

*   还有一些其他好处；例如，如果需要，可以单独更新这些模块。

模块化可以带来性能优势，并且您的应用程序可以运行得更快，尤其是 ASP.NET Core 应用程序。