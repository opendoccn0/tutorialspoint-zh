# ASP.NET WP - 处理视频

* * *

在本章中，我们将介绍如何在网页上显示视频。在 ASP.NET 中，您可以轻松播放 Flash (*.swf)、媒体播放器 (*.wmv) 和 Silverlight (*.xap) 视频。

*   有时您可能需要在您的网站上显示视频。

*   您可以通过链接到已有视频的网站（例如 YouTube、Dailymotion 等）来显示视频。

*   要将这些网站的视频直接嵌入到您自己的页面中，您需要从网站获取 HTML 标记，然后将其复制到您的页面中。

## 如何嵌入视频？

让我们看一个简单的示例，我们将在其中嵌入来自 YouTube 的视频。首先，我们需要创建一个新的 CSHTML 文件。

![嵌入视频](img/802df0dc52fca61609f5b95ce7d523a3.png)

在名称字段中输入**EmbededVideo.cshtml ，然后单击“确定”。**

```
<!DOCTYPE html>
<html lang = "en">

   <head>
      <meta charset = "utf-8" />
      <title>Embedded Video Example</title>
   </head>

   <body>
      <h1>Embedded Video Example</h1>
      <p>The following video provides an introduction to WebMatrix:</p>

      <iframe 
         width = "560" 
         height = "315" 
         src = "http://www.youtube.com/embed/fxCEcPxUbYA"
         frameborder  ="0" 
         allowfullscreen>\
      </iframe>

   </body>
</html>

```

让我们运行应用程序并指定以下 url - **http://localhost:36905/embededvideo**然后您将看到以下输出。

![嵌入式视频](img/e33c71700bc1f3ff43195e717e37fef2.png)

您现在可以简单地播放视频。

![嵌入式视频示例](img/a5c3e263be9100ebad13dc5298abbc4d.png)

## 选择一名球员

如果您想播放您自己网站上提供的视频。您可以使用视频帮助程序播放站点中的视频，该帮助程序会直接在页面中呈现媒体播放器。

*   如您所知，视频文件有多种格式，每种格式通常需要不同的播放器和不同的播放器配置方式。

*   在 ASP.NET Razor 页面中，您可以使用视频助手在网页中播放视频。

*   视频助手简化了在网页中嵌入视频的过程，因为它会自动生成对象并嵌入通常用于向页面添加视频的 HTML 元素。

视频助手支持以下媒体播放器 -

*   Adobe Flash

*   Windows媒体播放器

*   微软银光

使用 Windows Media Player 显示视频

让我们看一个简单的示例，在该示例中我们将使用 Windows Media Player 在网页上显示视频。首先，我们将创建一个新的 CSHTML 文件。

![新教堂](img/f730c8beb5d7ea2635fe8362de44b9ed.png)

在名称字段中输入 MediaPlayer.cshtml，然后单击“确定”。

现在，让我们在您的网站中创建一个新文件夹并将其命名为**Media**，然后添加您要在网页上播放的视频文件，如以下屏幕截图所示。

![媒体文件](img/f5ea57004d2b14d4598f5941b96ba927.png)

现在替换 FlashPlayer.cshtml 文件中的以下代码。

```
<!DOCTYPE html>
<html>

   <head>
      <title>Flash Video</title>
   </head>

   <body>
      @Video.Flash(path: "Media/Intro_WebMatrix.swf",
      width: "400",
      height: "600",
      play: true,
      loop: true,
      menu: false,
      bgColor: "red",
      quality: "medium",
      scale: "exactfit",
      windowMode: "transparent")
   </body>

</html>

```

当您运行此应用程序并指定以下 url - **http://localhost:36905/MediaPlayer**时，您将看到以下错误。

![服务器错误](img/b3ca3d6a0c7b79c3552498a7a4c30d47.png)

这是因为我们还没有安装Web helper。为此，我们从 WebMatrix 打开 NuGet。

![NuGet 画廊](img/c500f529d9bb478ef363c42de605df5f.png)

搜索**ASP.NET Web Helpers Library**，然后单击安装。安装成功完成后，您可以通过指定相同的 url 再次运行应用程序，您将看到它将使用 Windows Media Player 播放视频。

![网络助手库](img/f287b60143157972a29028c89ee39920.png)

同样，您也可以使用**Silverlight 播放器**和**Flash 播放器**在网页上显示视频。