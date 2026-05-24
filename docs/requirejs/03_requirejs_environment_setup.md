# RequireJS - 环境设置

* * *

在本章中，我们将了解如何为 RequireJS 设置环境。为此，您需要下载最新版本的 RequireJS 库。您可以下载[缩小版本](http://requirejs.org/docs/release/2.3.3/minified/require.js)或[详细版本](http://requirejs.org/docs/release/2.3.3/comments/require.js)。

下载后，我们需要将**require.js**文件包含在您的 libs 文件夹中，您的项目结构应如下所示 -

```
projectname/
|--index.html
|--libs/
   |---main.js
   |---require.js
   |---helper/
      |----util.js

```

我们需要定义一个 html 文件为**index.html**，其中加载 RequireJS，如下所示。

```
<html>
   <head>
      <script data-main = "libs/main" src = "libs/require.js"></script>
   </head>

   <body>
      <h1> RequireJS Sample Page </h1>
   </body>
</html>

```

请注意，脚本标记中仅包含具有 RequireJS 调用的**require.js**来加载脚本。

## Node 中的 RequireJS

有两种方法可以获取 Node 适配器。

*   **npm** - 您可以从命令提示符安装最新版本的 requirejs，如下所示。

```
npm install requirejs

```

*   下载**r.js** - 您可以从[下载](http://requirejs.org/docs/download.html#rjs)页面下载**r.js**文件，并从**r.js**[存储库](https://github.com/requirejs/r.js)页面下载源代码。