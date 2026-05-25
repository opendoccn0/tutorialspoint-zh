# ASP.NET WP - 入门

* * *

在本章中，我们将了解如何使用 ASP.NET 网页启动一个简单的示例。首先，我们将创建一个新网站和一个简单的网页。

## 如何创建一个空白网站？

首先，启动我们在前一章中安装的 Microsoft WebMatrix。

![网络矩阵新站点](img/3a59d93d2c951daea2e9d70b2d172d1d.png)

我们将创建一个空白站点，然后添加一个页面。首先，单击“新建”，它将显示内置模板。

![内置模板](img/ebce866755dc12c31e3393b45e8d022c.png)

模板是为不同类型的网站预先构建的文件和页面。要查看默认情况下可用的所有模板，请选择“模板库”选项。

![模板库选项](img/f790b0588ca92ec05b1b0f2344af81f0.png)

选择空站点模板并输入站点名称。在本例中，我们输入了**FirstWebPageDemo**作为站点名称，然后我们必须单击下一步。

![网页演示](img/09e6fcad9abe19f8b05e241d4801f8f4.png)

它将安装所需的软件包。安装完成后，WebMatrix 将创建并打开该站点，如以下屏幕截图所示。

![WebMatrix 创建](img/424d6b93714194df0c110d6a086b2a7d.png)

## 创建 ASP.NET 网页

现在，为了了解并熟悉 WebMatrix 和 ASP.NET 网页，让我们通过单击“主页”选项卡中的“新建”来创建一个简单的网页。

![ASP.NET 网页](img/631e9c68d5b123c2bc0961fe3714cd27.png)

WebMatrix 显示文件类型列表，如以下屏幕截图所示。

![网络矩阵显示器](img/85d71a54eae0ab473e4fe0d56ecb8886.png)

选择**CSHTML**，然后在“名称”框中输入**FirstPage.cshtml**并单击“确定”。

![首页 CSHTML](img/ec876a7de0f0a44dd8884df7d2aaad54.png)

现在您可以看到 WebMatrix 已创建页面并在编辑器中打开它。

让我们首先更新**FirstPage.cshtml**页面，如以下程序所示。

```
@{ }
<!DOCTYPE html>
<html lang = "en">

   <head>
      <meta charset = "utf-8" />
      <title>Welcome to ASP.NET Web Pages Tutorials</title>
   </head>

   <body>
      <h1>Hello World, ASP.NET Web Page</h1>
      <p>Hello World!</p>
   </body>

</html>

```

现在，为了测试此网页，让我们选择“主页”选项卡上“运行”选项下方的箭头，然后选择“Internet Explorer”，如以下屏幕截图所示。

![第一个网页](img/68a732ea2bd506a051a9b05c0d7dd071.png)

现在您将看到以下空白网页。

![IE浏览器](img/cbbb242a4ddc647194e21603e0b0cb24.png)

现在让我们在浏览器中指定以下 url - **http://localhost:46023/firstpage**，您将看到以下输出。

![你好世界](img/934e3042f365618b408df4f7055b73fd.png)