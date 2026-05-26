# Pure.CSS - 环境设置

有两种使用 Pure 的方法：

*   **本地安装** - 您可以在本地计算机上下载 `pure.css` 文件并将其包含在 HTML 代码中。
*   **基于 CDN 的版本** - 您可以直接从内容分发网络 (CDN) 将 `pure.css` 文件包含到您的 HTML 代码中。

## 本地安装

*   转至 [https://purecss.io/start/](https://purecss.io/start/) 下载可用的最新版本。
*   将下载的 `pure-min.css` 文件放在您网站的目录中，例如 `/css`。

### 例子

您可以将 `css` 文件包含在 HTML 文件中，如下所示：

[现场演示](http://tpcg.io/VjNakr)

```html
<html>
   <head>
      <title>The PURE.CSS Example</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel="stylesheet" href="pure-min.css">

      <style>
         .grids-example {
            background: rgb(250, 250, 250);
            margin: 2em auto;
            border-top: 1px solid #ddd;
            border-bottom: 1px solid #ddd;			
            font-family: Consolas, 'Liberation Mono', Courier, monospace;
            text-align: center;					
         }
      </style>

   </head>

  <body>
      <div class="grids-example">
         <div class="pure-g">
            <div class="pure-u-1-3"><p>First Column</p></div>
            <div class="pure-u-1-3"><p>Second Column</p></div>
            <div class="pure-u-1-3"><p>Third Column</p></div>
         </div>
      </div>
   </body>
</html>
```

它将产生以下结果 - [/purecss/src/first_application.htm](/purecss/src/first_application.htm)

## 基于CDN的版本

您可以直接从内容分发网络 (CDN) 将 `pure.css` 文件包含到您的 HTML 代码中。`yui.yahooapis.com` 提供最新版本的内容。

在本教程中，我们使用 `yui.yahooapis.com` CDN 版本的库。

### 例子

现在让我们使用 PureCSS.io CDN 中的 `pure.css` 重写上面的示例。

[现场演示](http://tpcg.io/iNHqqc)

```html
<html>
   <head>
      <title>The PURE.CSS Example</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "stylesheet" href = "https://yui.yahooapis.com/pure/0.6.0/pure-min.css">

      <style>
         .grids-example {
            background: rgb(250, 250, 250);
            margin: 2em auto;
            border-top: 1px solid #ddd;
            border-bottom: 1px solid #ddd;			
            font-family: Consolas, 'Liberation Mono', Courier, monospace;
            text-align: center;					
         }
      </style>
   </head>

   <body>
      <div class = "grids-example">
         <div class = "pure-g">
            <div class = "pure-u-1-3"><p>First Column</p></div>
            <div class = "pure-u-1-3"><p>Second Column</p></div>
            <div class = "pure-u-1-3"><p>Third Column</p></div>
         </div>
      </div>
   </body>
</html>
```

它将产生以下结果 - [/purecss/src/first_application.htm](/purecss/src/first_application.htm)