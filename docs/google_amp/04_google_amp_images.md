# Google AMP - 图片

* * *

Google AMP 页面中使用的图像与标准 html 页面中使用的图像类似，但唯一的区别是标签名称与一些附加属性的使用方式。本章详细讨论这些内容。

观察下面所示的语法 -

### 标准HTML

```
<img src = ”example.jpg” width = ”300” height = ”250” alt = ”Example” ></img>

```

### 在 AMP 页面中

```
<amp-img src = "example.jpg" alt = "Example" height = "300" width = "250" ><//amp-img>

```

**请注意， img**中的标签已更改为**amp-img**。

## 为什么使用amp-img而不是img？

将 img 更改为 amp-img 的原因是为了更好地控制页面布局和加载图像的网络请求。Amp 向图像资源添加延迟加载，并根据页面上可用的其他资源确定加载的优先级。

### 例子

请观察以下代码以更好地理解 -

```
<!doctype html>
<html amp lang = "en">
   <head>
      <meta charset = "utf-8">
      <script async src = "https://cdn.ampproject.org/v0.js"></script>
      <title>Google AMP - Image</title>
      <link rel = "canonical" href = "http://example.ampproject.org/articlemetadata.html">
      <meta name = "viewport" content = "width = device-width,
         minimum-scale = 1,initialscale = 1">

      <style amp-boilerplate>
         body{
            -webkit-animation:
            -amp-start 8s steps(1,end) 0s1 normal both;-moz-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-msanimation:
            - amp-start 8s steps(1,end) 0s 1 normal both;animation:
            -amp-start 8s steps(1,end) 0s 1 normal both
         }
         @-webkit-keyframes 
         -ampstart{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
         -ampstart{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
         -ampstart{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
         -ampstart{from{visibility:hidden}to{visibility:visible}}@keyframes 
         amp-start{from{visibility:hidden}to{visibility:visible}}
      </style>
      <noscript>
         <style amp-boilerplate>
            body{
               -webkit-animation:none;
               -moz-animation:none;
               -msanimation:none;
               animation:none
            }
         </style>
      </noscript>
   </head>
   <body>
      <h1>Google AMP - Image Example</h1>
      <amp-img alt = "Beautiful Flower" src = "images/flower.jpg"
         width = "246"
         height = "205">
      </amp-img>
   </body>
</html>

```

### 输出

当您执行上面所示的代码时，您将发现结果如下所示 -

![AMP 图像](img/7ed0d13c8c96a4d56c3e6e15273fc3e4.png)

*您还可以通过将属性layout =“responsive”添加到amp-img*标签来使图像响应，如下所示

### 例子

请观察以下代码以更好地理解 -

```
<amp-img alt = "Beautiful Flower" src = "images/flower.jpg"
   width = "246"
   height = "205"
   layout = "responsive">
</amp-img>

```

### 输出

当您执行上面所示的代码时，您将发现结果如下所示 -

![AMP 图像已执行](img/e5b22e2347f47588425caee4674e9b21.png)