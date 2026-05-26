# Google AMP - 按钮

按钮是 AMP 的另一个功能。请注意，AMP 中的按钮没有变化，它们的使用方式与标准 HTML 按钮标记一样。与 AMP 页面中的按钮的唯一区别是其上的事件的工作方式。

在本章中，我们将看到一些示例来展示按钮的工作原理以及如何将其与 AMP 组件一起使用。

## 灯箱示例代码

以下示例向我们展示了如何使用按钮显示/隐藏 `amp-lightbox`，如下所示 -

```html
<!doctype html>
<html amp lang = "en">
   <head>
      <meta charset = "utf-8">
      <script async src = "https://cdn.ampproject.org/v0.js"></script>
      <title>Google AMP - Amp Lightbox</title>
      <link rel = "canonical" href = "http://example.ampproject.org/article-metadata.html">
      <meta name = "viewport" content ="width = device-width,minimum-scale = 1,initial-scale = 1">
      <style amp-boilerplate>
         body{
            -webkit-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:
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
               -webkit-animation:none;-moz-animation:none;-ms-an
               imation:none;animation:none
            }
         </style>
      </noscript>
      <script async custom-element = "amp-lightbox" 
         src = "https://cdn.ampproject.org/v0/amp-lightbox-0.1.js">
      </script>
      <style amp-custom>
         amp-img {
            border: 1px solid #ddd;
            border-radius: 4px;
            padding: 5px;
         }
         button{ 
            background-color: 
            #ACAD5C; color: white; 
            padding: 12px 20px; 
            border: none; 
            border-radius: 4px; 
            cursor: pointer; 
            float: left;
         }
         .lightbox {
            background: rgba(211,211,211,0.8);
            width: 100%;
            height: 100%;
            position: absolute;
            display: flex;
            align-items: center;
            justify-content: center;
         }
      </style>
   </head>
   <body>
      <h3>Google AMP - Amp Lightbox</h3>
      <button on = "tap:my-lightbox">
         Show LightBox
      </button>
      <amp-lightbox id = "my-lightbox" layout = "nodisplay">
         <div class = "lightbox" on = "tap:my-lightbox.close" tabindex = "0">
            <amp-img alt = "Beautiful Flower"
               src = "images/flower.jpg"
               width = "246"
               height = "205">
            </amp-img>
         </div>
      </amp-lightbox>
   </body>
</html>
```

### 输出

![灯箱示例代码](img/723f6be87bfbb9d356371fe5c6948f3b.png)

![灯箱示例代码](img/2a0cfe2263c7a45c2e998d849e13b6c6.png)

现在，您可以单击屏幕上的任意位置来关闭灯箱。

在上面的示例中，我们使用了一个按钮，代码如下所示 -

```html
<button on = "tap:my-lightbox">
   Show LightBox
</button>
```

Next, we have added action on the button using `on` attribute as shown: `on = "tap:my-lightbox"`

当您点击按钮时，该操作就会发生。请注意，灯箱的 `id` 是给它的。当用户点击按钮时，灯箱将打开。同样，您可以使用带有 `on` 操作的按钮与任何组件进行交互。