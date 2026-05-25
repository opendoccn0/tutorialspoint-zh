# Microsoft Expression Web - 视频

* * *

在本章中，我们将学习如何向网站添加视频以及 Expression Web 支持哪些格式。借助视频，您可以轻松吸引潜在客户对您公司的产品或服务的注意。

Microsoft Expression Web 是一种网页设计工具，可简化向网页添加促销、营销或培训视频的过程。您可以轻松地将视频插入到 Microsoft Expression 的设计视图中。

默认情况下，Expression Web 支持 Silverlight、Adobe Flash、WMV、ASF、MWA、AVI、WVX 和 MPEG 等视频编码格式。

## 例子

现在让我们通过一个例子来逐步了解添加视频的过程。

**步骤 1** - 添加一个新的 HTML 文件并将其命名为**videodemo.html**。

![视频演示](img/ead7380b330c08256132c736e073cee0.png)

**步骤 2** - 在网页内要插入视频的位置单击鼠标。假设我们要在标题下方添加视频。

![已插入视频](img/d19a7905a181ecc60597686e38eeab22.png)

**步骤 3** - 转到**“插入”**菜单→ **“媒体”**，这将打开包含表达式默认支持的视频播放器格式列表的子菜单。让我们选择**Windows Media Player**。

![Windows媒体播放器](img/ab8bf506a5f004a59fe3832d4e339ae0.png)

**步骤 4** - 找到您要使用的视频。选择视频文件的名称，然后单击“插入”按钮将其插入到网页中。按 Ctrl + S 保存文件，您将看到“保存嵌入文件”对话框。

![保存嵌入文件](img/b6ccf006e32e698ed33e9f7d768ffd0f.png)

**步骤 5** - 单击“确定”，您将看到媒体文件已添加到网站文件夹中。

![媒体文件](img/8eb807bd6ea35790c3f34eaa38c12deb.png)

**以下是videodemo.html 页面**中的代码。

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml">  
   <head> 
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" /> 
      <title>Untitled 1</title> 
   </head>  

   <body> 
      <h1> Video Demo</h1> 
      <p> 
         <object id = "media1" height = "200" type = "video/x-ms-wmv" width = "200"> 
            <param name = "filename" value = "logo.wmv" /> 
         </object> 
      </p> 
   </body> 
</html> 

```

**步骤 6** - 现在让我们在浏览器中预览网页。您将看到视频正在播放。

![浏览器中的网页](img/f1ee6a9e3a4291aeecc78dd8aa63ae1b.png)