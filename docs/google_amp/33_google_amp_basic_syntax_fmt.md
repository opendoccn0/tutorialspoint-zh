# Google AMP - 基本语法

在本章中，我们将讨论开始使用 Google AMP 页面的基本要求。

## 示例放大器页面

放大器页面的基本示例如下所示 -

```html
<!doctype html>
<html amp>
   <head>
      <meta charset = "utf-8">
      <title>Amp Sample Page</title>
      <link rel = "canonical" href = "./regular-html-version.html">
      <meta name = "viewport" content = "width = device-width,
      minimum-scale = 1,initial-scale = 1">
      <style amp-custom>
         h1 {color: red}
      </style>

      <style amp-boilerplate>
         body{
            -webkit-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;animation:
            -amp-start 8s steps(1,end) 0s 1 normal both
         }
         @-webkit-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}
      </style>
      <noscript>
         <style amp-boilerplate>
            body{
               -webkit-animation:none;
               -moz-animation:none;
               -ms-animation:none;
               animation:none}
         </style>
      </noscript>
      <script async src = "https://cdn.ampproject.org/v0.js">
      </script>
   </head>
   <body>
      <h1>Amp Sample Page</h1>
      <p>
         <amp-img 
            src = "images/christmas1.jpg" 
            width = "300" 
            height = "300" 
            layout = "responsive">
         </amp-img>
      </p>
   </body>
</html>
```

## 强制标签

放大器页面中需要包含一些强制性标签。本节详细讨论它们 -

*   我们必须确保将`amp`或 ⚡ 添加到 `html` 标签，如下所示

```html
<html amp>
   OR 
<html ⚡>
```

*   我们应该将 `<head>` 和 `<body>` 标记添加到 html 页面。

如果您错过任何强制性元标记，放大器验证可能会失败。这里显示了一些要添加到页面头部的强制性mets标签 -

```html
<meta charset="utf-8">
   <meta name  =  "viewport" 
      content = "width = device-width,
      minimum-scale = 1,
      initial-scale = 1">
```

*   将 `rel="canonical"` 的链接添加到 `head` 标签内

```html
<link rel = "canonical" href = "./regular-html-version.html">
```

*   带有 `amp-boilerplate` 的样式标签 -

```html
<style amp-boilerplate>
   body{
     -webkit-animation:
      -amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:
      -amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:
      -amp-start 8s steps(1,end) 0s 1 normal both;animation:
      -amp-start 8s steps(1,end) 0s 1 normal both
   }
   @-webkit-keyframes 
   -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
   -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
   -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
   -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes 
   -amp-start{from{visibility:hidden}to{visibility:visible}}
</style>
```

*   带有 `amp-boilerplate` 的 `Noscript` 标签 -

```html
<noscript>
   <style amp-boilerplate>
      body{
         -webkit-animation:none;
         -moz-animation:none;
         -ms-animation:none;
         animation:none}
   </style>
</noscript>
```

*   添加了异步的 `amp` 脚本标记如下所示。这是最重要的标签 -

```html
<script async src = "https://cdn.ampproject.org/v0.js">
</script>
```

*   如果您想向页面添加自定义 css，则应该使用此标签。请注意，我们无法在 `amp` 页面中调用外部样式表。要添加自定义 css，所有 css 都必须放在这里 -

```html
<style amp-custom>
   //all your styles here
</style>
```

您可以在浏览器中使用页面 URL 末尾的 `#development=1` 来验证上述页面。

现在，让我们在浏览器中进行相同的测试。我已在本地托管该页面并将其保存为 `amppage.html`。

上面要测试的url是

`http://localhost/googleamp/amppage.html#development=1`

### 例子

```html
<!doctype html>
<html amp>
   <head>
      <meta charset = "utf-8">
      <title>Amp Sample Page</title>
      <link rel = "canonical" href = "./regular-html-version.html">
      <meta name = "viewport" content = "width=device-width,
      minimum-scale = 1,initial-scale = 1">
      <style amp-custom>
         h1 {color: red}
      </style>
      <style amp-boilerplate>
         body{
            -webkit-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;animation:
            -amp-start 8s steps(1,end) 0s 1 normal both
         }
         @-webkit-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}
      </style>
      <noscript>
         <style amp-boilerplate>
            body{
               -webkit-animation:none;
               -moz-animation:none;
               -ms-animation:none;
               animation:none}
         </style>
      </noscript>
      <script async src = "https://cdn.ampproject.org/v0.js">
      </script>
   </head>
   <body>
      <h1>Amp Sample Page</h1>
      <p>
         <amp-img 
            src = "images/christmas1.jpg" 
            width = "300" 
            height = "250" 
            layout = "responsive">
         </amp-img>
      </p>
   </body>
</html>
```

### 输出

![放大器示例页面](img/9b48652b606bb7fcf67ae16c152c2828.png)

您可以在开发者控制台中查看放大器验证状态，如下所示 -

![验证开发人员](img/8254f65fa3bc90921e72f41520906174.png)

它使我们的 AMP 验证成功，因为我们已经为有效的 amp 页面添加了所有必需的强制标签。