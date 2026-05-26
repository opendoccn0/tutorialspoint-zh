# 水平导航

在本章中，我们将学习如何向网站添加水平导航或**菜单项。**

## 步骤 1
要创建菜单项或水平导航，让我们在包含菜单项列表的 `index.html` 文件中的 `<div id = "top-nav">` 中添加以下代码。

```html
<div id = "top-nav"> 
   <ul> 
      <li></li> 
      <li></li> 
      <li></li> 
      <li></li> 
   </ul> 
</div>
```

## 步骤 2
这是顶部菜单的简单项目符号列表。要创建超链接，请转到**设计视图**或**代码视图**。

![设计视图](img/2f8e7c61f16c8a1d6bd634f2a8c60a4b.png)

## 步骤 3
选择要用作超链接的项目，然后按 `Ctrl + K`。

![超链接](img/ab61e0bf45a2aa676968e8b6f40f900c.png)

## 步骤 4
单击**屏幕提示...**按钮。

![屏幕提示](img/6782076517593213bfa730bc3ef206c9.png)

## 步骤 5
输入您想要作为屏幕提示的文本，然后单击**确定**。

![插入超级链接](img/280925e7a2d5d0eca5be8d6170ecf869.png)

## 步骤 6
在**要显示的文本**字段中，输入 `Home` 并选择 `index.html` 文件，然后单击**确定**。

![要显示的文本](img/391bee060765b88ddea57709cb987c9a.png)

## 步骤 7
同样，添加其他菜单项的超链接，如以下代码所示。

```html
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
               <li><a href = "index.html" title = "Menu Item 2.">Menu Item 2</a></li> 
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

## 步骤 8
要设置顶部导航的样式，请转到**“管理样式”**面板。

![管理样式](img/e1b3b1d7f344878ce48fe19d4efe56b8.png)

## 步骤 9
右键单击 `#top-nav` 并选择**修改样式**。选择**边框**类别并将宽度更改为**细**。

![顶部导航](img/ae88fb10f700e22af68143aa59380d48.png)

## 步骤 10
选择**框**类别并取消选中填充**“全部相同”**，然后在**顶部**和**底部**字段中输入 `10`。

![盒子](img/0ded537d6b10c009ff5d3a9960931479.png)

## 步骤 11
转到**位置**类别。

![职位类别](img/fbde60148d5fdd5a966286c9f02ff49b.png)

## 步骤 12
从**高度**字段中删除 `50`，然后单击**确定**。从**应用样式**面板中，单击**新建样式...**

![高度场](img/2c49469884c9f2853f92f746a59b742d.png)

## 步骤 13
在**选择器**字段中输入 `#top-nav ul`，然后从**定义于**下拉列表中选择**现有样式表**。在**块**类别中，从**文本对齐**字段中选择**居中**，然后转到**列表**类别。

![顶部导航 ul](img/faf11fe9c8da546d66422ed48c0e49c9.png)

## 步骤 14
从**列表样式类型**字段中选择**“无”**，然后单击**确定**。

![列表样式类型](img/12dc942aee7050afcf06acdf907bde0f.png)

## 步骤 15
再次从**“应用样式”**面板中，单击**新建样式...**，在**选择器**字段中输入 `#top-nav ul li`。然后从**定义于**下拉列表中选择**现有样式表**，然后转到**布局**类别。

![风格适用](img/acfe2c70205f12a3deec27ba45b8ccd2.png)

## 步骤 16
从**显示**字段中选择**内联**，然后单击**确定**。

![排队](img/c422dec0432076a15755259e469bc234.png)

## 步骤 17
转到**应用样式**面板，单击**新建样式...**。在**选择器**字段中输入 `#top-nav ul li a`，然后从**定义于**下拉列表中选择**现有样式表**，然后选择**白色**作为**字体颜色**。

![顶部导航 ul li](img/2940b1a4f9b75f0390c717c31b5222ec.png)

## 步骤 18
转到**背景**类别。

![背景类别](img/520e1eda4f3bca00643ff71c1cdf09c2.png)

## 步骤 19
选择**绿色**作为**背景颜色**并转到**“盒子”类别**。

![选择绿色](img/6aa832b368c36bbf765348de27468e2e.png)

## 步骤 20
设置**填充**值并单击**确定**。

## 步骤 21
现在让我们再次转到**应用样式**面板并单击**新样式**。在**选择器**字段中输入 `#topnav ul li a:hover`，然后从**定义于**下拉列表中选择**现有样式表**，然后选择**黑色**作为**字体颜色**。

![填充值](img/e5f24413e321ea1236703922fc79e810.png)

## 步骤 22
现在转到**背景类别**。

![字体颜色](img/8548e09292daa8d59aabad8a23d28c91.png)

## 步骤 23
当鼠标悬停在菜单项上时选择菜单选项的**背景颜色**并转到**边框**类别。

![边框类别](img/b68118b10609166f89962cddd0c96457.png)

## 步骤 24
选择**边框样式**、**宽度**和**颜色**，然后单击**确定**。要检查其外观，请转到**文件**菜单并选择**在浏览器中预览**。

![边框样式](img/985a0ad92090d4290fa71290d4018b83.png)

当您将鼠标悬停在任何菜单项上时，它将更改背景和字体颜色。