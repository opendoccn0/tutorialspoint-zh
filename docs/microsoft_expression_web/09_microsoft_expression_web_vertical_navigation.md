# 垂直导航

* * *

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

当您将鼠标悬停在任何菜单项上时，它将更改其背景和字体颜色。**