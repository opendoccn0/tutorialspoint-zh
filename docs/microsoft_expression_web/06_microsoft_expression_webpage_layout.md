# Microsoft Expression Web - 网页布局

* * *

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

![页面布局](img/7f4e134bc07fae1729da773ba0c9e5e7.png)**