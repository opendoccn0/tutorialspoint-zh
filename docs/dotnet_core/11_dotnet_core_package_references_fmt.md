# .NET Core - 包参考

在本章中，我们将讨论如何在 .NET Core 应用程序中添加包以及如何查找特定包。我们可以直接去NuGet添加包，但是这里我们会看到一些其他的地方。

现在让我们转到位于此处的 .NET Core 源代码 - [https://github.com/dotnet/corefx](https://github.com/dotnet/corefx)

![源代码](img/518036a2db5e19a5202bdbbc143fa952.png)

## 查找包

在 CoreFx 存储库中，打开`src`文件夹 -

![核心FX](img/265fb1da621c1a19af03be7ca7142796.png)

您将看到与不同包相对应的文件夹的完整列表。现在让我们搜索 Json -

![杰森](img/238ec8741deb33faa1e702e0d9e72fba.png)

## 反向包搜索

还有另一种方法可以找到你的包，如果你熟悉.NET Framework，你可能知道各种类型，但是.NET Core中包的组装完全不同，你不会知道包在哪里。

如果您知道类型，则可以使用[https://packagesearch.azurewebsites.net/进行反向包搜索](https://packagesearch.azurewebsites.net/)

![反向套餐](img/c7b1d0ab085b2590baef2573bcb92ef1.png)

您可以在此处输入您想要查找的任何类型的包裹。然后，该站点将扫描 NuGet 并为您找到相关的包。

现在让我们搜索`DataContractJson`。

![数据契约Json](img/826155598bcc50874391f7719e82c3d9.png)

现在你会看到我们得到了相同的包；让我们点击包。

![包裹](img/1628a2eb429b9197e8abb1f5f95309e9.png)

您现在将看到 NuGet 页面；您需要确认您需要这个包。您可以使用几种方法将其添加到您的应用程序中。

## 添加包到项目

让我们打开`project.json` 文件。

```json
{ 
   "version": "1.0.0-*", 
   "buildOptions": { 
      "emitEntryPoint": true 
   }, 
   "dependencies": { 
      "Microsoft.NETCore.App": { 
         "type": "platform", 
         "version": "1.0.1" 
      } 
   }, 
   "frameworks": { 
      "netcoreapp1.0": { 
         "imports": "dnxcore50" 
      } 
   } 
}
```

这是新的项目格式，在此文件中您将看到依赖项部分。让我们添加一个新的依赖项，如下所示。

```json
{ 
   "version": "1.0.0-*", 
   "buildOptions": { 
      "emitEntryPoint": true 
   }, 
   "dependencies": { 
      "Microsoft.NETCore.App": { 
         "type": "platform", 
         "version": "1.0.1" 
      }, 
      "System.Runtime.Serialization.Json": "4.0.2" 
   }, 
   "frameworks": { 
      "netcoreapp1.0": { 
         "imports": "dnxcore50" 
      } 
   } 
}
```

现在，如果您查看引用，您将看到`System.Runtime.Serialization.Json`包已添加到您的项目中。

![跑步](img/8887cc9c498a8180e44d461eba0a8480.png)

另一种方法是转到 NuGet 管理器并浏览要添加的包。

![浏览套餐](img/2376c3740b57f66d84af57c32022d0e0.png)