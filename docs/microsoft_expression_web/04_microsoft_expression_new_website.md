# Microsoft Expression Web - 新网站

* * *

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

![打开网络](img/db3b9273f59763a9a9126e1af6c1a48a.png)**