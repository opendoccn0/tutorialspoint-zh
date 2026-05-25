# Microsoft Expression Web - 快速指南

* * *

# Microsoft Expression Web - 概述

Microsoft Expression Web 是一款功能齐全的专业工具，用于设计、开发和发布符合 Web 标准的功能丰富的网站。您可以使用 Expression Web 创建网页和网站，以便您在计算机和托管帐户之间传输文件。

Expression Web 可以使用 HTML5、CSS 3、ASP.NET、PHP、JavaScript、XML+XSLT 和 XHTML 来设计和开发网页。

Expression Web 4 需要 .NET Framework 4.0 和 Silverlight 4.0 才能安装和运行。

## Microsoft Expression Web - 历史

Microsoft Expression Web - 历史 Microsoft 于 2006 年 5 月 14 日发布了 Expression Web 的第一个社区技术预览版 (CTP)。

**Microsoft Expression Web 4**于 2010 年 6 月 7 日发布。

*   它添加了 HTML 插件选项以及对基于 Web 的功能的访问，用于在无法安装在用户系统上的浏览器（例如 Mac OS X 或 Linux 浏览器）上测试页面。

*   它还提供了 SEO 检查器，您可以使用它根据最佳实践分析已创建的网站，以获得尽可能高的搜索引擎排名。

### 表达式 Web 服务包

Expression Web 服务包 Expression Web 4 Service Pack 1 于 2011 年 3 月发布，并添加了对 HTML5 和 CSS IntelliSense 的支持。

Expression Web 4 Service Pack 2 于 2011 年 7 月发布。它修复了许多问题并引入了新功能，例如 -

*   jQuery IntelliSense 支持
*   用于管理片段的面板
*   交互式快照面板
*   代码视图中的注释/取消注释功能，以及
*   工作区和工具栏自定义。

2012年12月，微软宣布Expression Studio将不再是一个独立的产品。**Expression Blend**正在集成到 Visual Studio 中，而**Expression Web**和**Expression Design**现在将成为免费产品。

## 系统要求

要使用 Microsoft Expression Web 创建网站，您的计算机应满足以下要求 -

*   您应该至少拥有带有 Service Pack 3 的 Windows XP 或最新操作系统。
*   您应该拥有一台配备 1 GHz 或更快处理器的 PC。
*   您的 PC 应具有 1 GB 或更多 RAM。
*   您的 PC 应具有 2 GB 或更多可用硬盘空间。
*   您应该拥有 .NET Framework 4.0 和 Silverlight 4.0。
*   您的 PC 应支持 Microsoft DirectX® 9.0 显卡。
*   您应该有 DVD 兼容驱动器。
*   您应该拥有 1024 × 768 或更高分辨率的 24 位颜色显示器。
*   某些产品功能需要 Firefox 3.0 或更高版本、Internet Explorer 8。因此您应该拥有相同的版本。

实际要求和产品功能可能会因您的系统配置和操作系统而异。

# 环境设置

Microsoft 提供免费版本的 Microsoft Expression Web，可以从[https://www.microsoft.com/en-pk/download/details.aspx?id=36179下载](https://www.microsoft.com/en-pk/download/details.aspx?id=36179)

## 安装

**步骤 1** - 在安装 Expression Web 之前，您需要安装 .NET Framework 4.0。

**步骤 2** - 下载完成后，运行安装程序。将显示以下对话框。

![安装](img/3c440873f5292e6987a167a12c097ba0.png)

**步骤 3** - 单击“接受”按钮。

**步骤 4** - 选择是单选按钮，然后单击下一步。

![是按钮](img/b96035c76e07b5532da40fb45010cedd.png)

**步骤 5** - 您也可以选择其他位置进行安装。选择位置并单击“安装”按钮。

![地点](img/1d241c4b535ce920ebe32f46385cdfec.png)

安装过程开始。

![安装过程开始](img/0f78292c806c80881eb526423a519b1c.png)

安装完成后，您将看到以下对话框。

![安装完成](img/a42e09e21496b4e3fead402508551ac9.png)

**步骤 6** - 单击“完成”继续。

# Microsoft Expression Web - 新网站

在上一章中，我们已经安装了 Microsoft Expression Web，现在我们准备开始使用它。在本章中，我们将学习如何从头开始创建一个新网站。

## 创建网站

要创建新网站，请打开 Microsoft Expression Web。

![创建网站](img/f318bd37e3346b152a50084c6ceb83cf.png)

接下来，您需要按照下面给出的步骤进行操作。

**步骤 1** - 选择**站点 → 新站点...**菜单选项。

![新网站](img/e117d49612f84674a0b64d93b41e3e29.png)

**步骤 2** - 它将打开以下对话框，您可以从中创建或导入不同类型的网站。

![一页网站](img/fb680451cfe37334f6732b0081c6234c.png)

**步骤 3** - 为了简单起见，我们选择**General → One Page Site**。

*   指定位置，或者您可以浏览到要创建新网站的位置。

*   在名称字段中输入您的网站名称，然后单击“确定”。

![一般的](img/9b917dd3e3dd1a4170cad1e569d9becc.png)

**步骤 4 - 将创建一个名为****default.htm**的新网页。让我们右键单击该文件并单击“重命名”选项，将其重命名为**index.html 。**

![指数](img/8732c62dc948e2afd57de3f60761ab18.png)

**步骤 5** - Expression Web 中使用的默认**文档类型**是 -

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml"> 

```

只需切换到**代码视图**即可看到它。

![代码视图](img/dd7b34b837de2f07c4df66eb7ed83a2c.png)

**您可以从Tools → Page Editor Options → Authoring**更改文档类型。

![工具](img/1cce4753ed569b3296277b328d0a1c23.png)

**步骤 6** - 现在，让我们在**body标签内添加****<h1>**标签和一些文本，如以下代码所示。

 **```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml"> 
   <head> 
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" /> 
   </head> 

   <body> 
      <h1> 
         This my first Web page 
      </h1> 
   </body> 
</html> 

```

**步骤 7** - 要在浏览器中查看我们的网页，请转到“文件”菜单并选择“**在浏览器中预览”→“任何浏览器”**，例如 Internet Explorer。

![预览浏览器](img/5dd38d6c8063828442c1e0b5599aa9fa.png)

它将在 Internet Explorer 中打开我们的网站。

![打开网络](img/db3b9273f59763a9a9126e1af6c1a48a.png)

# Microsoft Expression Web - 空白网页

由于我们已经创建了网站，现在我们需要创建主页。在上一章中，我们创建了一个单页网站，当时我们的主页是由 Expression Web 自动创建的。因此，如果您创建了一个空白网站，那么您将需要为您的网站创建一个主页。

Microsoft Expression Web 可以创建以下类型的页面 -

*   超文本标记语言
*   ASPX
*   ASP
*   PHP
*   CSS
*   母版页
*   动态网页模板
*   JavaScript
*   XML
*   文本文件

在本章中，我们将创建一个 HTML 页面及其相应的样式表。

## 创建空白页

要创建空白页面，您只需转到“文件”菜单并选择“**新建”→“页面...”**菜单选项。

![空白页](img/794e3ff09c9e40c99ccba759217de522.png)

在新对话框中，您可以创建不同类型的空白页面，例如 HTML 页面、ASPX 页面、CSS 页面等，然后单击“确定”。

![空白页](img/b90e4362ba5044c15f31c9b81448efda.png)

正如您在此处看到的，Microsoft Expression Web 已添加默认代码。

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml">  
   <head> 
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" /> 
      <title>Untitled 1</title> 
   </head>  

   <body> 
      <h1> 
         This is a blank web page 
      </h1> 
   </body> 
</html> 

```

如您所见，新创建的页面的文件名为**Untitled_1.html**或**Untitled_1.htm**。您需要按 Ctrl + S 保存页面并指定名称。

由于我们的网站已经包含一个**index.html**页面，因此我们不需要另一个页面。但是，如果您创建了一个空网站，请将此页面命名为**index.html**。

要在浏览器中查看您的网页，请转到“文件”菜单，然后选择“**在浏览器中预览”→“任何浏览器”**，例如 Internet Explorer。

![空白网页](img/177a6c09142092525fb6847cb95e836e.png)

## 创建 CSS 页面

让我们逐步引导您完成创建 CSS 页面的过程。

**步骤 1** - 要创建 CSS 页面，请转到“文件”菜单并选择“**新建”→“页面...”**菜单选项。

![新一页](img/81c1ce4d648774bdc4a94331ab00e5d8.png)

**步骤 2** - 选择**常规 → CSS**并单击确定。

![通用 CSS](img/cd428769aace4055b4625a607e2841ba.png)

**步骤 3** - 保存页面并输入样式表的名称。

![保存页面](img/90266a8a14ec7ad4352abc730abbbbe0.png)

**步骤 4** - 单击**“保存”**按钮。

![节省](img/e625570e39c8dac6adf18282fd61669b.png)

**步骤 5** - 现在，让我们转到 index.html 页面。

![索引HTML](img/bbaa219fa27f98696dd4549fab003867.png)

**步骤 6** - 在**管理样式面板**中，单击**附加样式表**。

![附加样式表](img/ace9ce53896c5461088a80caf20f4c2d.png)

**步骤 7** - 浏览到样式表，然后从“附加到”中选择当前页面，从“附加为”中选择链接，然后单击确定。

![附加为](img/3cb507c7556a714a477aca53f4dfa20c.png)

**步骤 8** - 现在，您将看到 index.html 页面中自动添加了一个新行。

```
<link href = "sample.css" rel = "stylesheet" type = "text/css" /> 

```

**步骤 9** - **body**元素定义文档的主体。要设置**<body>**标签的样式，我们需要创建一个新样式。首先，在设计视图中选择正文标签，然后单击“应用样式”面板或“管理样式”面板中的“新建样式...”，这将打开“新建样式”对话框。

![应用样式](img/33d05ba75c54f854b03b94f13aafc3ea.png)

在这里，您可以为您的风格定义不同的选项。第一步是从选择器下拉列表中选择正文，然后从“定义于”下拉列表中选择现有样式表。

**步骤 10** - 从 URL 中选择**example.css**文件。左侧有一个类别列表，如字体、背景等，当前字体突出显示。根据您的要求设置字体相关信息，如上面的屏幕截图所示，然后单击“确定”。

![示例 CSS](img/1328dfe1a6485563cd5c928dc23cf927.png)

**步骤 11** - 现在您可以在设计视图中看到背景颜色和字体已更改为我们选择的内容。现在，如果您打开sample.css 文件，您将看到所有信息都自动存储在CSS 文件中。

![CSS文件](img/e2a9f24e255b02b0ca096366be1ccfc7.png)

让我们在浏览器中预览我们的网页。您将观察到该样式是从 CSS 文件应用的。

![样式空白页](img/dbacdbf943ce6184dd496bc5f3644e81.png)

# Microsoft Expression Web - 网页布局

在本章中，我们将介绍网页的基本布局。在创建网页布局之前，我们需要考虑我们的内容，然后设计我们想要如何呈现该内容，因为它将在我们的网站上可见。

如何呈现我们的内容，以便我们的观众找到我们的网站，然后留下来查看，这取决于我们。布局可能包括顶部的公司徽标或横幅、导航菜单、可能包含多个列的内容区域以及页面底部的页脚。

以前，开发人员使用表格来实现这种外观。表格创建了一组用于创建行和列的框。现在，网页设计师使用**<div>**来形成框，并使用 CSS 将这些框放置在页面上。

## <div> 标签

以下是 <div> 标签的一些功能。

*   <div> 标签定义 HTML 文档中的分区或部分，并且可以轻松管理、设置样式和操作这些分区或部分。

*   它用于对块元素进行分组，以使用 CSS 格式化它们。

*   浏览器通常在 div 元素之前和之后放置一个换行符。

*   <div> 标签是块级元素。

*   <div> 标签可以包含几乎任何其他元素。

*   <div> 标签不能位于 <p> 标签内。

## 例子

让我们看一个简单的示例，在该示例中我们将使用 <div> </div> 标签来创建各种框和样式规则。

**步骤 1** - 打开 Expression Web，然后打开我们在上一章中创建的**index.html页面。**

![索引.html 页面](img/eb6d9d43a3bd391a90b452d481953a5c.png)

**步骤 2** - 如上面的屏幕截图所示，默认情况下代码视图突出显示。**您可以在代码视图**或**设计视图**中工作，但您也可以看到拆分视图，它将同时打开代码视图和设计视图。因此，让我们选择**“拆分视图**”选项。

![拆分视图](img/6d25118456e21185a32333c7b4106582.png)

**步骤 3** - **body**元素定义文档的主体。要设置 <body> 标签的样式，我们需要创建一个新样式。首先在设计视图中选择正文标签，然后单击“应用样式”面板中的**“新建样式...** ”，这将打开“新建样式”对话框。在这里，您可以为您的风格定义不同的选项。

![索引.html 页面](img/08053117ea710d4ecea7f686a79ec3f8.png)

**步骤 4** - 第一步是从**选择器下拉列表中选择****正文**，然后从“定义于”下拉列表中选择现有样式表。从 URL 中，选择我们在上一章中创建的 CSS 文件。

 **左侧有字体、背景等**类别**列表，并且当前字体突出显示。根据您的要求设置字体相关信息，如上面的屏幕截图所示。

![类别](img/20600fa9f67504317a55be86d8d35548.png)

**步骤 5** - 选择您想要的**背景颜色**。您还可以使用浏览器按钮选择背景图像。完成背景后，如果需要，可以定义边框。

![背景颜色](img/3174b795cc932fcdf7f25a0db5148484.png)

**步骤 6** - 让我们选择边框的**双线选项，并从下拉列表中选择宽度和颜色。**完成样式后，单击“确定”。

![双线](img/4a680630b17ac8a978b9ba3dad30bb60.png)

**步骤 7** - 现在您可以在设计视图中看到背景颜色已更改为我们选择的颜色。如果打开sample.css 文件，您将看到所有信息都自动存储在CSS 文件中。

![更改背景颜色](img/d305fe94b54959514148ea524388d1db.png)

**步骤 8** -再次转到**index.html页面，然后将****<div>**从“工具箱”面板拖放到打开的页面上。

![<div>](img/47da6fc9d5aa210083417684226f1cb1.png)

**步骤 9** - 在**代码视图**上方，您将看到**<body>**和**<div>**标签，单击**<div>**标签，然后在“应用样式”面板中单击“新样式...”。这将打开“新建样式”对话框。

在选择器字段中输入“#container”。哈希标记 # 是一个 ID 选择器。从“定义于”下拉列表中，选择现有样式表并选中“将新样式应用于文档选择”选项。转到背景类别。

![代码视图](img/76bcecfbc73f7bc3edee5336d587e819.png)

**步骤 10** - 选择背景颜色，让我们选择白色，然后转到框类别。

![盒子类别](img/6a29d638d3e0a81b84133a2202626467.png)

**步骤 11** - 定义**填充**和**边距**，然后转到**位置**类别

![位置](img/aba46561b463cc043010e5e9cfe60fd3.png)

**步骤 12** - 将宽度设置为 90%。但是，不要指定高度，因为我们希望容器在输入内容时展开。单击“确定”按钮。

![展开容器](img/a68eaa151d39f0b0b5d85b7149d0de79.png)

同样，让我们​​为页眉、顶部导航、左侧导航、主要内容和页脚添加样式。

### 样本.css

以下是添加所有上述样式后，**sample.css** style-sheet中的代码。

```
body { 
   font-family: Calibri; 
   font-size: medium; 
   font-weight: normal; 
   font-style: normal; 
   font-variant: normal; 
   text-transform: none; 
   color: #0000FF; 
   background-color: #CCFFFF; 
   background-image: none; 
   border: medium double #FF0000; 
} 

#container { 
   background-color: #FFFFFF; 
   padding: 8px; 
   margin: 8px; 
   width: 90%; 
} 

#header {  
   background-color: #54B431;   
   background-repeat: no-repeat;  
   background-position: right center;  
   height: 170px;  
} 

#top-nav {  
   height: 50px;  
   border-top: solid medium #006600;  
   border-bottom: solid medium #006600;  
   background-color: #FFFFFF;  
}  

#left-nav {  
   margin: 20px 0px 10px 0px;  
   width: 180px;  
   float: left;  
   border: thin dashed #006600;  
} 

#main-content {  
   margin: 20px 10px 10px 200px;  
   background-color: #CCFFCC; 
} 

#footer {  
   border-top: 2px solid #006600;  
   clear: both;  
   padding: 10px 0px;  
   text-align: center;  
 } 

```

### 索引.html

以下是添加所有 <div> 标签后 index.html 文件中的代码。

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml">  
   <head> 
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" /> 
      <style type = "text/css"></style> 
      <link href = "sample.css" rel = "stylesheet" type = "text/css" /> 
   </head>  

   <body> 
      <div id = "container"> 
         <div id = "header"></div> 
         <div id = "top-nav"></div> 
         <div id = "left-nav"></div> 
         <div id = "main-content"></div> 
         <div id = "footer"></div> 
      </div> 
   </body> 
</html> 

```

### 输出

设计视图中的页面布局将如以下屏幕截图所示。

![页面布局](img/7f4e134bc07fae1729da773ba0c9e5e7.png)

# Microsoft Expression Web - HTML 布局

在本章中，我们将学习另一种设计页面布局的方法。在上一章中，我们使用样式表将样式应用于页眉、页脚等。但是您也可以在 HTML 页面本身中指定样式，而无需使用额外的样式表。

这不是设计布局的推荐方法，但是为了理解目的，我们将在这里介绍这种技术。尝试按照下面给出的步骤进行操作。

**步骤 1** - 让我们添加一个 HTML 页面并将其命名为**layoutdemo.html**

![布局演示](img/dbfb3736f88f6061aa66f3f880bbbb0d.png)

**步骤 2** - 现在从工具箱添加**<div> 标签。**

![<div> 标签](img/a25a2aec26a67f3f61c87fed167fdcee.png)

**步骤 3** - 在**“应用样式”**面板中，单击**“新样式...”**

![应用样式](img/bf24ee51f5dd743c961285dc2c0c52fb.png)

**步骤 4** - 当您从“定义于”下拉列表中选择当前页面选项时，样式将保存在同一 HTML 页面中。设置页面的字体，然后转到背景类别。

![定义于](img/435372d673a1548ac48d81f6517ec588.png)

**步骤 5** - 设置背景颜色。您还可以设置“边框”、“框”和“位置”类别，然后单击“确定”。

![职位类别](img/4f740c0d292f4ed49384be32d1293dad.png)

### 布局演示.html

您可以看到样式已添加到同一个 HTML 文件中。

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml">  
   <head> 
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" /> 
      <title>Untitled 1</title> 
      <style type = "text/css">
         #container { 
            font-family: Arial, Helvetica, sans-serif; 
            font-size: medium; 
            font-weight: normal; 
            font-style: normal; 
            font-variant: normal; 
            text-transform: capitalize; 
            color: #800000; 
            background-color: #C0C0C0; 
            padding: 8px; 
            margin: 8px; 
            width: 90%; 
         } 
      </style> 
   </head>  

   <body> 
      <div id = "container"></div> 
   </body> 
</html> 

```

同样，您可以添加其他样式，如页眉、页脚、主要内容等，如上所示。

# 水平导航

在本章中，我们将学习如何向网站添加水平导航或**菜单项。**

**步骤 1** - 要创建菜单项或水平导航，让我们在包含菜单项列表的 index.html 文件中的**<div id = “top-nav”>**中添加以下代码。

```
<div id = "top-nav"> 
   <ul> 
      <li></li> 
      <li></li> 
      <li></li> 
      <li></li> 
   </ul> 
</div>

```

**步骤 2** - 这是顶部菜单的简单项目符号列表。要创建超链接，请转到**设计视图**或**代码视图**。

![设计视图](img/2f8e7c61f16c8a1d6bd634f2a8c60a4b.png)

**步骤 3** - 选择要用作超链接的项目，然后按 Ctrl + K。

![超链接](img/ab61e0bf45a2aa676968e8b6f40f900c.png)

**步骤 4** - 单击屏幕提示...按钮。

![屏幕提示](img/6782076517593213bfa730bc3ef206c9.png)

**步骤 5** - 输入您想要作为屏幕提示的文本，然后单击“确定”。

![插入超级链接](img/280925e7a2d5d0eca5be8d6170ecf869.png)

**步骤 6** - 在**要显示的文本**字段中，输入**Home**并选择 index.html 文件，然后单击确定。

![要显示的文本](img/391bee060765b88ddea57709cb987c9a.png)

**步骤 7** - 同样，添加其他菜单项的超链接，如以下代码所示。

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml">  
   <head> 
      <meta content = "text/html; charset=utf-8" http-equiv = "Content-Type" /> 
      <style type = "text/css"></style> 
      <link href = "sample.css" rel="stylesheet" type = "text/css" /> 
   </head>  

   <body> 
      <div id = "container"> 
         <div id = "header"></div> 
         <div id = "top-nav"> 
            <ul> 
               <li><a href = "index.html" title = "Site Home Page">Home</a></li> 
               <li><a href = "index.html" title = "Menu Item 1.">Menu Item 1</a></li> 
               <li><a href = "index.html" title =  "Menu Item 2.">Menu Item 2</a></li> 
               <li><a href = "index.html" title = "Menu Item 3.">Menu Item 3</a></li> 
            </ul> 
         </div> 
         <div id = "left-nav"> </div> 
         <div id = "main-content"> </div> 
         <div id = "footer"> </div> 
      </div> 
   </body>  
</html>

```

**步骤 8** - 要设置顶部导航的样式，请转到**“管理样式”**面板。

![管理样式](img/e1b3b1d7f344878ce48fe19d4efe56b8.png)

**步骤 9** - 右键单击**​​“#top-nav”**并选择修改样式。选择“边框”类别并将宽度更改为细。

![顶部导航](img/ae88fb10f700e22af68143aa59380d48.png)

**步骤 10** - 选择框类别并取消选中填充“全部相同”，然后在顶部和底部字段中输入 10。

![盒子](img/0ded537d6b10c009ff5d3a9960931479.png)

**步骤 11** - 转到**职位**类别。

![职位类别](img/fbde60148d5fdd5a966286c9f02ff49b.png)

**步骤 12 - 从****高度**字段中删除 50 ，然后单击“确定”。从“应用样式”面板中，单击“新建样式...”

![高度场](img/2c49469884c9f2853f92f746a59b742d.png)

**步骤 13** -在选择器字段中输入**#top-nav ul ，然后从“定义于”下拉列表中选择现有样式表。**在“块”类别中，从测试对齐字段中选择中心，然后转到“列表”类别。

![顶部导航 ul](img/faf11fe9c8da546d66422ed48c0e49c9.png)

**步骤 14** -从**列表样式类型**字段中选择**“无” ，然后单击“确定”。**

**![列表样式类型](img/12dc942aee7050afcf06acdf907bde0f.png)

**步骤 15** - 再次从**“应用样式”**面板中，单击“新建样式...”，在“选择器”字段中输入**#top-nav ul li 。**然后从“定义于”下拉列表中选择现有样式表，然后转到布局类别。

![风格适用](img/acfe2c70205f12a3deec27ba45b8ccd2.png)

**步骤 16** -从**显示字段中选择****内联**，然后单击确定。

**![排队](img/c422dec0432076a15755259e469bc234.png)

**步骤 17** - 转到应用样式面板，单击新建样式...在选择器字段中输入**#top-nav ul li a ，然后从“定义于”下拉列表中选择现有样式表，然后选择白色作为字体颜色。**

![顶部导航 ul li](img/2940b1a4f9b75f0390c717c31b5222ec.png)

**步骤 18** - 转到**背景**类别。

![背景类别](img/520e1eda4f3bca00643ff71c1cdf09c2.png)

**步骤 19** - 选择**绿色**作为背景颜色并转到**“盒子”类别**。

![选择绿色](img/6aa832b368c36bbf765348de27468e2e.png)

**步骤 20** - 设置**填充值**并单击“确定”。

**步骤 21** - 现在让我们再次转到“应用样式”面板并单击“新样式”。在选择器字段中输入**#topnav ul li a:hover ，然后从“定义于”下拉列表中选择现有样式表，然后选择****黑色**作为**字体颜色**。

![填充值](img/e5f24413e321ea1236703922fc79e810.png)

**步骤 22** - 现在转到**背景类别**。

![字体颜色](img/8548e09292daa8d59aabad8a23d28c91.png)

**步骤 23** - 当鼠标悬停在菜单项上时选择菜单选项的背景颜色并转到“边框”类别。

![边框类别](img/b68118b10609166f89962cddd0c96457.png)

**步骤 24** - 选择边框样式、宽度和颜色，然后单击“确定”。要检查其外观，请转到“文件”菜单并选择“在浏览器中预览”。

![边框样式](img/985a0ad92090d4290fa71290d4018b83.png)

当您将鼠标悬停在任何菜单项上时，它将更改背景和字体颜色。

# 垂直导航

在本章中，我们将学习如何向网站添加垂直导航或菜单项。让我们一步一步来。

**步骤 1** - 要创建菜单项或垂直导航，我们在包含菜单项列表的 index.html 文件中的**<div id = “left-nav”>中添加以下代码。**

```
<div id = "left-nav"> 
   <p>Site Navigation</p> 
   <ul> 
      <li></li> 
      <li></li> 
      <li></li> 
      <li></li> 
   </ul> 
</div> 

```

**步骤 2** - 这是顶部菜单的简单项目符号列表。要创建超链接，请转到**设计视图**或**代码视图**。

![项目符号列表](img/7d77c387704e9b81541c3cfdda119ba1.png)

**步骤 3** - 选择要用作超链接的项目，然后按 Ctrl + K。

![超链接](img/ab61e0bf45a2aa676968e8b6f40f900c.png)

**步骤 4** - 单击屏幕提示...按钮。**输入您想要作为屏幕提示的**文本，然后单击“确定”。

![屏幕提示](img/6782076517593213bfa730bc3ef206c9.png)

**步骤 5** - 在**要显示的文本**字段中，输入**Home**并选择 index.html 文件，然后单击确定。

![插入超级链接](img/280925e7a2d5d0eca5be8d6170ecf869.png)

在此阶段，我们的 index.html 页面如下所示 -

![HTML 页面外观](img/f17b64a6dbf4a2414b59b7d268a9c930.png)

**步骤 6** - 为其他菜单项添加更多超链接，如以下代码所示。

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns = "http://www.w3.org/1999/xhtml">
   <head>
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" />
      <style type = "text/css"></style>
      <link href = "sample.css" rel = "stylesheet" type = "text/css" />
   </head>

   <body>
      <div id = "container">
         <div id = "header"></div>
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
         <div id = "main-content"></div> 
         <div id = "footer"></div> 
      </div> 
   </body>  
</html>  

```

**步骤 7** - 要设置顶部导航的样式，请转到“管理样式”面板。右键单击**#left-nav**并选择修改样式...

![修改样式](img/32f912b415be61bd17b94e6b8eea77c4.png)

**步骤 8** - 在字体大小字段中输入值 0.9，然后从字体大小旁边的下拉列表中选择**em ，然后转到 Box 类别。**

![选择他们](img/4f73e829ae2b07dde2be5791db4f346a.png)

**步骤 9** - 检查填充“全部相同”，然后在顶部字段中输入 5，然后单击“确定”。从“应用样式”面板中，单击“新建样式...”

![应用样式面板](img/253f5403749a406569c59a06415bcef4.png)

**步骤 10** -在选择器字段中输入**#left-nav ul 。**从“定义于”下拉列表中选择现有样式表，然后在“列表”类别中，从“列表样式类型”字段中选择“无”，然后单击“确定”。

![左导航 ul](img/2279f8f40f1a5b44a5ac58fd1a184570.png)

**步骤 11** - 再次从**“应用样式”**面板中单击**“新建样式”**。取消选中填充“全部相同”。在底部字段中输入 0.2，然后单击“确定”。

![新款式](img/777d59e571c90177b14874c9dad2af2a.png)

**步骤 12** -在选择器字段中输入**#left-nav ul li ，然后从“定义于”下拉列表中选择现有样式表，然后转到框类别。**

![左导航](img/f30714ba10b976ead0fc445e0476111e.png)

**步骤 13** - 转到“应用样式”面板并单击“新建样式”。

![转到应用样式](img/f3ffd73dfb61af803ad264c2a7663320.png)

**步骤 14** -在选择器字段中输入**#left-nav ul li a ，然后从“定义于”下拉列表中选择现有样式表，然后选择白色作为字体颜色。**

![左导航 ul li a](img/0f5a557df28b1ff3f6d85f4ef21fea32.png)

**步骤 15** - 转到背景类别。选择颜色作为背景颜色

![背景](img/5292b3813613ef52dc76cc0fabb18c9f.png)

**步骤 16** - 转到**Box**类别并设置填充值。

![框值](img/91a6eaf519f5e99ca295b3d0b3b3af2d.png)

**步骤 17** - 转到**布局**类别。从**显示**下拉列表中选择**块**，然后单击“确定”。

**![选择区块](img/ca1aeb0e58f39efe9dd7613a38ece3b4.png)

**步骤 18** - 现在让我们再次转到“应用样式”面板并单击“新建样式”。在选择器字段中输入**#left-nav ul li a:hover ，然后从“定义于”下拉列表中选择现有样式表。**选择黑色作为字体颜色。

![填充值](img/e5f24413e321ea1236703922fc79e810.png)

**步骤 19** - 现在转到背景类别。当鼠标悬停在菜单项上时，选择菜单选项的背景颜色，然后单击“确定”。

![菜单项](img/cd95426b662fb9653974e20559e0c97f.png)

**步骤 20** - 要检查它的外观，请转到“文件”菜单并在浏览器中选择“预览”。

![文件菜单](img/789f72133e7bcdc3b67868c39a02d377.png)

当您将鼠标悬停在任何菜单项上时，它将更改其背景和字体颜色。

# Microsoft Expression Web - 验证页面

在本章中，我们将学习如何确保 HTML 和 CSS 代码都有效。Microsoft Expression Web 提供了多种方法来检查网页是否有代码错误以及与特定 HTML 和 CSS 架构不兼容的代码。

*   状态栏和代码视图会提醒您单个页面中的代码错误和不兼容性，而兼容性任务窗格会列出一个或多个页面或整个网站中的所有代码错误和不兼容性。

*   Expression Web 通过使用基于页面中 DocType 声明的文档架构来识别不兼容的代码。

*   如果页面不包含 DocType 声明或 DocType 无法识别，Expression Web 将使用**辅助架构**。

当您创建网站并在其页面上工作时，您应该养成验证页面的习惯。Microsoft Expression Web 具有多种工具，在验证网页时非常有用。Expression web 中有两个非常有用的选项，因此让我们转到“工具”菜单并选择“页面编辑器选项”。

![次要架构](img/a729dda6f2065ac470d5e94c5dca0c1c.png)

常规选项卡提供两个选项 -

*   **突出显示无效的 HTML** - 选中此选项后，它将以特定的配色方案显示无效的 HTML，并在黄色背景上以红色文本默认显示。

*   **突出显示不兼容的 HTML** - 选中此选项后，它将在与 HTML 标准不兼容的代码下方显示波浪下划线。

## 状态栏

当当前打开的网页包含代码错误时，您会看到“**检测到代码错误”**图标（在以下屏幕截图中突出显示）。

假设您忘记了 </div> 标签中的符号“>” -

```
<div id = "footer"></div>

```

在这种情况下，程序窗口底部的状态栏会显示“检测到代码错误”图标。

![状态栏](img/94290fcad556d244ec91ff8b5e4986a2.png)

当您从下拉菜单中选择“转到错误”时，它将带您到存在错误的行，您可以轻松修复语法。

当页面包含与指定 DocType 不兼容的代码时，状态栏会显示“**检测到 HTML 不兼容”**图标。

假设您使用“hre”而不是“href”作为超链接，这是一个错误。

```
<li><a href = "index.html" title = "Site Home Page">Home</a></li> 

```

状态栏显示“检测到 HTML 不兼容性”图标，如以下屏幕截图所示。

![检测到的图标](img/54f1b1a198cf9bc63b539cfd48bd29ba.png)

当您从下拉菜单中选择“转到错误”时，它将带您到存在错误的行，您可以轻松修复语法。

![转到错误处](img/922bccb27bfc737300c629ded9f0a02f.png)

## 兼容性报告

兼容性报告检查页面和 CSS 文件是否存在代码错误以及与您指定的 DocType 和 CSS 架构不兼容的代码。您可以生成仅检查特定文件或整个网站的报告。

**步骤 1** - 要生成兼容性报告，请转到工具菜单并单击兼容性报告...选项。

![兼容性报告](img/02441be98f3e1e1c25bd9a306339ce3b.png)

**步骤 2** - 兼容性检查器对话框提供了不同的选项来仅检查站点中的特定文件，打开这些文件或在文件夹列表任务窗格或网站视图中选择它们。根据要求选择选项，然后单击“检查”按钮。

![兼容性检查器](img/6aa95ae98cf80b01cf6b5e6d50663733.png)

**步骤 3** - 兼容性任务窗格打开，报告生成的状态显示在任务窗格的底部。双击任何行，它将带您到存在错误的位置。

![兼容性任务窗格](img/bedf5c460ce6048fdcd23d39d43dc135.png)

# 动态网页模板

动态 Web 模板是基于 HTML 的网页主副本，您可以创建它来包含设置、格式和页面元素，例如文本、图形、页面布局、样式和可修改的网页区域。

当您将动态 Web 模板附加到网站中的页面时，该模板将定义这些页面的布局。您可以在网站中使用任意数量的动态 Web 模板，并且可以将动态 Web 模板附加到任意数量的页面。

通过使用动态 Web 模板，您可以创建共享相同布局的 HTML 页面。除了提供共享布局之外，您还可以使模板中的某些区域可供编辑，同时防止更改该模板中的其他区域。

这意味着您可以允许其他人添加和编辑内容，但仍保留页面布局和模板本身。

## 对动态 Web 模板的需求

网站设计最重要的概念是保持网站一致的外观和感觉，使用动态网页模板您可以实现这一目标。动态网页模板提供 -

*   基本页面，例如站点地图、联系方式、关于和搜索页面。访问者应该能够从网站上的任何页面访问您的主页。

*   整个网站的导航一致。

*   整个网站的外观保持一致。

## 创建动态网页模板

要创建动态 Web 模板 (DWT)，请从空 HTML 页面开始并将其另存为***.dwt 文件**。让我们一步步来了解更多。

**步骤 1** - 打开 index.html 文件并选择“**文件”→“另存为...”**菜单选项，这将打开“另存为”对话框。

![菜单选项](img/1baf29450dabbfc255391a88070bad24.png)

从保存类型下拉列表中选择动态 Web 模板 (*.dwt)，并将文件名从索引更改为 master.dwt，**然后**单击保存按钮。

**步骤 2** - 现在，您将看到文件夹列表中创建了一个新文件 master.dwt。让我们创建一个新的 HTML 文件并将其命名为index_2.html。让我们打开 master.dwt 文件，并在设计视图或代码视图中右键单击主要内容的 <div> 标记内部。

![HTML 文件](img/049868e7da1498aca074426c333f1ac0.png)

**步骤 3** - 从菜单中选择“管理可编辑区域...”，这将打开“可编辑区域”对话框。

![可编辑区域](img/13d14f3b0ea42b80d5256c4eed5a2ed0.png)

**步骤 4** - 在区域名称中，输入可编辑区域的名称，然后单击添加。如果需要，请重复添加其他可编辑区域。

![地区名称](img/dff8ac1a60fa2da1013e6b64b8cca11f.png)

**步骤 5** - 添加所有可编辑区域后，单击“关闭”。现在转到index_2.html 文件并在文件夹列表中选择它。

![所有可编辑区域](img/0d4d9c5e5a61e9fbd9ad3446f2c80b65.png)

**步骤 6** - 转到“格式”菜单并选择**“动态 Web 模板”→“附加动态 Web 模板...** ”，这将打开“附加动态 Web 模板”对话框。

![动态网页模板](img/20eb132169fe6cf26eadc84937f8cfe6.png)

**步骤 7** - 选择**动态 Web 模板**，这里是 master.dwt 文件，然后单击“打开”按钮。您将收到一条警告消息。单击“是”。

![警告信息](img/30d44a31a4cf88a70d828d115dc36f5f.png)

**步骤 8** - 您可以看到相同的模板应用于index_2.html 文件。同样，您可以将相同的模板添加到网站中任意数量的 HTML 页面中。

![相同的模板](img/96297af9b9cf112e406e893ff937b5b4.png)

**步骤 9** - 在此页面上，您只能编辑主要内容部分。如果将鼠标移至其他部分，您将看到该部分不可编辑，并且鼠标光标也变为红十字圆圈。

![主要内容部分](img/bc77add2a9176a6b7c431bce14a07ec1.png)

**步骤 10** - 要查看其外观，请转到“文件”菜单并在浏览器中选择“预览”。

![选择预览](img/0c42380ed3ae4f67f1fa76e6b3a3d288.png)

# Microsoft Expression Web - 搜索页面

在本章中，我们将学习如何向网站添加搜索选项或搜索框。如果它是一个大型网站，那么您将需要在网站中设置一个搜索框，以便用户可以轻松找到任何数据。有许多免费的可用，例如 Windows Live、Google 等。

## Windows 实时搜索

以下步骤向您展示如何将 Windows Live 搜索框添加到您的网页，然后将搜索表单设置为搜索整个 Web 或仅搜索您的网站。

**步骤 1** - 创建一个新的 HTML 页面并将其命名为**SearchPage**。

![搜索页](img/c9b761ae382a6ca891bd7607ab779d97.png)

**步骤 2** - 转到“格式”菜单并选择**“动态 Web 模板”→“附加动态 Web 模板...”**选项。选择 master.dwt 文件并单击“打开”按钮。

![动态模板](img/d6315a24460a4bf7b98126eeb5ebc910.png)

**步骤 3** - 让我们在可编辑区域中添加以下代码。

```
<form method = "get" action = "http://search.live.com/results.aspx"> 
   <input type = "hidden" name = "cp" value = "1252"/> 
   <input type = "hidden" name = "FORM" value = "FREESS"/> 
   <table style = "background-color: #ffffff;"> 
      <tr> 
         <td>
            <a href = "http://search.live.com/"> 
               <img src = "http://search.live.com/s/affillogoLive.gif" 
                  style = "border:0px;" alt = "Live Search"/> 
            </a> 
         </td> 
         <td> 
            <input type = "text" name = "q" size = "30" /> 
            <input type = "submit" value = "Search Site"/> 
            <input type = "hidden" name = "q1" 
               value = "site:http://www.microsoft.com/expression"/> 
         </td> 
      </tr> 
   </table> 
</form>

```

![地区](img/2152a281813f7fddbc6ee6e38713ed70.png)

**步骤 4** - 保存页面。转到“文件”菜单并选择“在浏览器中预览”。

![保存页面](img/537e20d0447c06064b993c92d4729114.png)

**步骤 5** - 您将在网页中看到 Windows Live Search。让我们在搜索中输入一些内容，然后单击“搜索站点”按钮

![搜索站点按钮](img/86e13c71d5f0bb049fa079e0ab77452c.png)

**步骤 6** - 如您所见，它将在网络上搜索。如果您想将搜索限制为仅您的网站，则必须使用以下名称指定您的网站域，而不是[https://www.microsoft.com/expression](https://www.microsoft.com/expression)

```
<input type = "hidden" name = "q1" value = "site:http://www.microsoft.com/expression"/> 

```

**步骤 7** - 同样，您可以通过在可编辑区域中添加以下代码来添加 Google 搜索选项。

```
<form method = "get" action = "http://www.google.com/search"> 
   <div style = "border: 1px solid black; padding: 4px; width: 20em; margin: 0px auto 0px auto"> 
      <table border = "0" cellpadding = "0"> 
         <tr> 
            <td class = "center"> 
               <input type = "text" name = "q" size = "25" maxlength = "255" value = "" /> 
               <input type = "submit" value = "Google Search" /> 
            </td> 
         </tr> 
         <tr> 
            <td align = "center" style = "font-size: 75%"> 
               <input type = "checkbox" name = "sitesearch" 
                  value = " http://www.microsoft.com/expression" checked = "checked" /> 
               Only search this website<br /> 
            </td> 
         </tr> 
      </table> 
   </div> 
</form>   

```

**步骤 8** - 保存 HTML 页面，您将看到搜索框、搜索按钮、复选框和复选框标签。

![搜索框](img/2c4d0774fbb1147f1d6c7cccc7f48791.png)

**步骤 9** - 要限制用户仅搜索您的网站，请选中该复选框并转到“标记属性”面板，并将“值”属性设置为您网站的 URL，例如[https://www.microsoft.com/expression](https://www.microsoft.com/expression)。

![复选框](img/70f25568d458bcd306770f9015b8f14f.png)

**步骤 10** - 保存页面并在浏览器中预览。现在您将在网页中看到 Google 搜索选项。

![谷歌搜索选项](img/9fefcb57c5d6a893a2d43f14df63f208.png)

# Microsoft Expression Web - 图像

网页中大量使用图像，使它们看起来有趣并提供更好的用户体验。在本章中，我们将学习如何向网站添加图像。像往常一样，我们一步步来详细了解一下过程。

**步骤 1** - 要开始添加图像，让我们创建一个新的单页网站并将 default.html 文件的名称更改为 index.html。

![默认 HTML](img/8c1fed51943870fabbd09675165559e8.png)

**步骤 2** - 现在我们需要将图像包含到网站中，以便我们可以在网页中使用这些图像。让我们创建一个新文件夹。在文件夹列表中，右键单击网站名称。

![网站名称](img/7c5e808543df3d3f3e603f7199a4f66d.png)

**步骤 3** - 目前，此文件夹中没有图像。要在此文件夹中添加图像，只需从硬盘驱动器中选择并拖动图像，然后将其放在图像文件夹上即可。

![添加图片](img/3144665e9e62c4a614d241bb3f9018ef.png)

您将看到图像已添加到网站**图像**文件夹中，如以下屏幕截图所示。

![图片文件夹](img/db8807eaae7cbccf596f9ce7868cbe56.png)

**步骤 4** - 现在这些图像已包含在您的网站中，但网页中没有使用这些图像。在网页中添加图像的一种简单方法是将图像从图像文件夹中拖放到要在网页中添加图像的代码视图中。

假设我们要在标题下方添加图像。当您放下图像并释放鼠标按钮时，它将显示以下对话框。

![辅助功能属性](img/9fbdb393ab53eb70affa0513df14136c.png)

您可以在此处指定替代文本和详细说明。然后单击“确定”并保存网页。现在您可以看到**<img>**标签添加了图像的备用名称和来源。

![图片标签](img/8e6e9d6f0b152ec1d4f40d4af2765067.png)

**步骤 5** - 按照相同的过程添加第二个图像及其备用名称和来源。

现在**index.html**文件将显示如下 -

```
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" 
   "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"> 
<html xmlns = "http://www.w3.org/1999/xhtml">  
   <head> 
      <meta content = "text/html; charset = utf-8" http-equiv = "Content-Type" /> 
   </head>  

   <body> 
      <h1> Working with images </h1> 
      <img alt = "Beautiful Birds" src = "images/birds.jpg" /> 
      <img alt = "Other Birds" src = "images/birds2.jpg" /> 
   </body>  
</html> 

```

**步骤 6** -**图片属性**对话框使您可以访问最常用的图片属性。双击图像时，将显示图片属性框。

![图片属性](img/1ab8fe12a8dd651ef47aac5d856c5120.png)

在 Expression Web 中，图片属性对话框有两个选项卡：**“常规”**和**“外观”**。

**以下是“常规”选项卡**上的可用选项。

*   **图片**- 它包含图形图像的文件夹/文件名。

*   **替代文本**- 键入在下载图形、找不到图形或网站访问者将指针移到图形上时要为图片显示的文本。如果您的查看者正在使用屏幕阅读器，则该文本也将被屏幕阅读器使用。

*   **长描述**- 有时几句话可能不足以描述您的形象。图表和图形是示例。单击“浏览”选择包含图片详细说明的文件。

*   **位置**- 如果您想将图像链接到网页或更大的图像，请在此处插入超链接。

*   **目标框架**- 如果当前页面是框架页面，则此选项指示链接应显示在哪个框架中，或者您可以选择在新窗口中打开图像或页面。

**外观选项卡**上提供以下选项。

![外观选项卡](img/a05b7310e6ae5b877fb570c0d33938a5.png)

*   **环绕样式**- 指定图片在页面中的浮动方式，例如“无”、“左”或“右”。

*   **布局**- 在此部分中，您可以设置对齐方式、边框厚度、水平和垂直边距。

*   **大小**- Expression Web 根据图片的实际尺寸自动设置图像的宽度和高度属性。不要通过更改这些尺寸来调整图像大小，而是使用图形编辑器调整图像大小。

**步骤 7** - 现在，让我们在浏览器中预览网页；它将显示以下输出。

![网页](img/63f674f34475cc13c1c9844f06d39b38.png)

# Microsoft Expression Web - 超链接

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

如果您点击 Google 链接，它将引导您进入 Google 主页。**********