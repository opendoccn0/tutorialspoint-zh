# Material Design Lite - 环境设置

* * *

有两种使用 Material Design Lite 的方法 -

*   **本地安装**- 您可以在本地计算机上下载material.{primary}-{accent}.min.css 和material.min.js 文件并将其包含在HTML 代码中。

*   **基于 CDN 的版本**- 您可以将material.{primary}-{accent}.min.css 和material.min.js 文件直接从内容分发网络(CDN) 包含到您的HTML 代码中。

## 本地安装

请按照以下步骤安装 MDL -

*   转至[https://www.getmdl.io/started/index.html](https://www.getmdl.io/started/index.html)下载可用的最新版本。

*   然后，将下载的**material.min.js**文件放在您网站的目录中，例如/js和/css中的**material.min.css 。**

### 例子

现在您可以将*css*和*js*文件包含在 HTML 文件中，如下所示 -

[*现场演示*](http://tpcg.io/8gDkl7) *```
<html>
   <head>
      <title>The Material Design Lite Example</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "stylesheet" href = "material.min.css">
      <script src = "material.min.js"></script>
      <link rel = "stylesheet" href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <div class = "mdl-layout mdl-js-layout mdl-layout--fixed-drawer">
         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">Material Design</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">Features</a>
               <a class = "mdl-navigation__link" href = "">About Us</a>
               <a class = "mdl-navigation__link" href = "">Log Out</a>
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <div class = "page-content" style = "padding-left:100px;">Hello World!</div>
         </main>
      </div>

   </body>
</html>

```

上述程序将生成以下结果 -

[/materialdesignlite/src/first_application.htm](/materialdesignlite/src/first_application.htm)

## 基于CDN的版本

您可以直接从内容分发网络 (CDN) 将 js 和 css 文件包含到 HTML 代码中。**storage.googleapis.com**提供最新版本的内容。

> 在本教程中，我们使用该库的 storage.googleapis.com CDN 版本。

### 例子

现在，让我们使用 Google CDN 中的material.css 和material.js 重写上面的示例。

[*现场演示*](http://tpcg.io/i0tPuk) *```
<html>
   <head>
      <title>The Material Design Lite Example</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "stylesheet" href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <script src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js"></script>
      <link rel = "stylesheet" href = "https://fonts.googleapis.com/icon?family=Material+Icons">
   </head>

   <body>
      <div class = "mdl-layout mdl-js-layout mdl-layout--fixed-drawer">
         <div class = "mdl-layout__drawer">
            <span class = "mdl-layout-title">Material Design</span>
            <nav class = "mdl-navigation">
               <a class = "mdl-navigation__link" href = "">Home</a>
               <a class = "mdl-navigation__link" href = "">Features</a>
               <a class = "mdl-navigation__link" href = "">About Us</a>
               <a class = "mdl-navigation__link" href = "">Log Out</a>
            </nav>
         </div>

         <main class = "mdl-layout__content">
            <div class = "page-content" style = "padding-left:100px;">Hello World!</div>
         </main>
      </div>

   </body>
</html>

```

上述程序将生成以下结果 -

[/materialdesignlite/src/first_application.htm](/materialdesignlite/src/first_application.htm)**