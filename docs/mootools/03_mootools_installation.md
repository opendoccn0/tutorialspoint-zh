# MooTools - 安装

* * *

MooTools 是一个功能强大的 JavaScript 库，用于使用面向对象范例设计 DOM 对象。本章介绍如何安装和使用 MooTools 库以及 JavaScript。

要安装 MooTools 库，请按照以下步骤操作 -

### 第 1 步：下载 MooTools Core 和 MooTools More 库

您可以从以下链接 MooTools-Core 和 MooTools [-More下载最新版本的](http://mootools.net/more/builder)[MooTools Core](http://mootools.net/core)和MooTools More 库。当您点击链接时，您将被引导至浏览器中的以下屏幕 -

![MooTools核心库](img/295d32271436890da3126e653be10a66.png)

和，

![MooTools 更多库](img/a5dd08d6ffc72134fba8e987c25dc979.png)

单击下载按钮，您将获得最新版本的 MooTools 库。在本教程中，我们使用**MooTools-Core-1.6.0.js**和**MooTools-More-1.6.0.js**库。

### 步骤 2：将 MooTools Core 和更多库上传到服务器

现在，您的文件系统中已经有了 MooTools 库。我们必须将这些库复制到应用程序网页可用的服务器（工作区）中。对于本教程，我们使用**C:\MooTools\workspace\**目录位置。

因此，将**MooTools-Core-1.6.0.js**和**MooTools-More-1.6.0.js**文件复制到给定的目录位置。

### 步骤 3：将 MooTools Core 和 More 库链接到脚本标签中

JavaScript 库是一个**.js**文件。如果您将此库包含到 JavaScript 代码中，请将其包含在脚本标记中，如下所示。看一下下面的代码片段。

```
<script type = "text/javascript" src = "MooTools-Core-1.6.0.js"></script>
<script type = "text/javascript" src = "MooTools-More-1.6.0.js"></script>

```