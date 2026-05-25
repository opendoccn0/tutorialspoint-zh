# Microsoft Expression Web - 超链接

* * *

在本章中，我们将学习如何在网站中使用超链接。使网络变得如此广阔的原因之一是网页链接到其他网页的能力。几乎所有网页中都可以找到**超链接或链接。**

超链接还允许用户单击并转到不同的页面、页面内的某个位置、图像或整个 Internet 上的另一个位置。以下是超链接的一些重要特征 -

*   Expression Web 的超链接工具和选项使超链接的使用变得非常容易。

*   Expression Web 超链接视图和报告还使查找和修复损坏和不正确的链接变得非常容易。

*   超链接可以是一个单词、一组单词或一个图像，单击它们会将您带到一个新文档或当前文档中的某个位置。

## 锚标签

在 HTML 中，**<a>**标记（称为锚标记）用于创建到另一个文档的链接。锚点可以指向另一个 html 页面、图像、文本文档或 pdf 文件等。**这是锚<a>**标签的基本代码。

```
<a href = "url">Text to be displayed as link<a>

```

*   在**<a>**标签中，“href”属性用于寻址文档的链接，锚标签的开始和结束之间的单词将显示为超链接。

*   当您将光标移到网页中的链接上时，箭头会变成一只小手。

*   URL 是指定协议、Web 服务器和文件路径的地址。

*   URL 有两种类型：**绝对 URL**和**相对**URL 。绝对**URL**包含完整地址，而**相对 URL 则**缺少地址的一个或多个部分。但是，Web 浏览器会从包含 URL 的页面获取缺失的信息。

### 例子

让我们看一个简单的示例，其中我们将使用**绝对**URL和**相对 URL**。

**步骤 1** - 首先，打开**index.html页面并在****主要内容**部分添加以下行。

```
<div id = "main-content">  
   <p> Absolute URL Example: </p> 
   <p>  Google </p> 
   <p>  Youtube </p> 
   <p> Relative URL Example: </p> 
   <p>  Home Page 2 </p>  
</div> 

```

**以下是index.html**页面的完整实现。

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml">  
   <head> 
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" /> 
      <style type = "text/css"> 
         #left-nav ul li a:hover { 
            color: #000000; background-color: #116611; 
         } 

         #left-nav ul li a:hover { 
            color: #000000; background-color: #66FF99; 
         } 
      </style> 
      <link href = "sample.css" rel = "stylesheet" type = "text/css" /> 
   </head> 
   <body> 
      <div id = "container"> 
         <div id = "header"> </div> 
         <div id = "top-nav"> 
            <ul> 
               <li><a href = "index.html" title = "Site Home Page">Home</a></li> 
               <li><a href = "index.html" title = "Menu Item 1.">Menu Item 1</a></li> 
               <li><a href = "index.html" title = "Menu Item 2.">Menu Item 2</a></li> 
               <li><a href = "index.html" title = "Menu Item 3.">Menu Item 3</a></li> 
            </ul> 
         </div> 

         <div id = "left-nav"> 
            <p>Site Navigation</p>  
            <ul> 
               <li><a href = "index.html" title = "Site Home Page">Home</a></li> 
               <li><a href = "index.html" title = "Navigation Item 1.">Navigation Item 1</a></li> 
               <li><a href = "index.html" title = "Navigation Item 2.">Navigation Item 2</a></li> 
               <li><a href = "index.html" title = "Navigation Item 3.">Navigation Item 3</a></li> 
            </ul> 
         </div> 

         <div id = "main-content">  
            <p> Absolute URL Example: </p> 
            <p>  Google </p> 
            <p>  Youtube </p> 
            <p> Relative URL Example: </p> 
            <p>  Home Page 2 </p> 
         </div> 
         <div id = "footer"> </div> 
      </div> 
   </body> 
</html> 

```

**步骤 2** - 让我们保存网页，您将在主要内容部分看到文本。

![保存网页](img/a61f1454fc8b1e87e1c700aa0f9258d3.png)

**步骤 3** - 在设计视图中，右键单击 Google，然后从菜单中选择超链接...，这将打开“**插入超链接”**对话框。

![谷歌](img/109b51605382621a66b28f49a99078f2.png)

**步骤 4** - 在“地址”字段中，指定 Google 主页的 URL，然后单击“确定”。同样，在设计视图中右键单击 YouTube，然后选择“超链接...”

![地址字段](img/af9f7058b7d36f5c1cc59463dc9a8c8c.png)

**步骤 5** - 在“地址”字段中，指定 YouTube 主页的 URL，然后单击“确定”。现在，相对右键单击“主页 2”，然后从菜单中选择“超链接...”，这将打开“插入超链接”对话框。

![主页2](img/86be41fc79abd5cfb8feb4da8af5e400.png)

**步骤 6** - 对于相对路径，在地址字段中选择index_2.html，Expression Web 将从index.html 文件中获取剩余路径，因为这两个文件位于同一目录中。单击“确定”。

可以看出，这些单词现在带有下划线，这意味着创建了超链接。

![已创建超链接](img/59a512ada2577567e40f6eb6e76831ac.png)

**步骤 7** - 默认字体颜色为蓝色，超链接的默认字体颜色也是蓝色。要更改超链接的默认颜色，请选择任何超链接，然后转到**“格式”**菜单，然后选择**“背景...** ”菜单选项。

![格式菜单](img/e07530bd436e6cb0c575212646a8f754.png)

您现在将看到以下对话框。

![对话](img/8517d1e05b038c9f27341bdbb4b01bb0.png)

**步骤 8** - 让我们将超链接颜色更改为绿色。

![超链接颜色](img/9e117f752042c7a45762e5dd210b4fb6.png)

在下面的屏幕截图中，您将看到超链接颜色已更改为绿色。

![更改超链接](img/b90319866dd9dd8c61f93ceb85c1a4c9.png)

**步骤 9** - 现在让我们在浏览器中预览此网页。

![预览网页](img/db24b9116bab6073ae6df677908e68df.png)

如果您点击 Google 链接，它将引导您进入 Google 主页。

![谷歌链接](img/3937052b47f971f92bfe05e4d303b204.png)

**步骤 10** - 同样，如果您返回主页并单击 YouTube 链接，它将引导您进入 YouTube 主页。让我们回到主页。

![Youtube 链接](img/a78ac70930af23865839187848f09ed4.png)

单击**Home Page 2**链接，您将看到它打开了**index_2.hmtl 文件**。

![主页](img/417bd8038838a45a732492b13d9e1c41.png)