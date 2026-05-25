# Microsoft Expression Web - 空白网页

* * *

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