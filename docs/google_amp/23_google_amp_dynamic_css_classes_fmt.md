# Google AMP - 动态 CSS 类

`amp-dynamic-css-classes` 将动态类添加到 `body` 标记中。在本章中，让我们了解这个标签的详细信息。

要使用 `amp-dynamic-css-classes`，我们需要添加以下脚本：

```html
<script async custom-element="amp-dynamic-css-classes" 
   src = "https://cdn.ampproject.org/v0/amp-dynamic-css-classes-0.1.js">
</script>
```

`amp-dynamic-css-classes` 负责处理两个重要的类：

*   `amp-referrer-*`
*   `amp-viewer`

让我们详细讨论它们中的每一个。

## `amp-referrer-*`

这些类别是根据用户的来路而设置的。这意味着如果用户来自 Google，则将设置与 Google 相关的 Referrer 类。Twitter 和 Pinterest 也是如此。

课程根据推荐人的类型提供。

例如，对于 Google，如果用户点击 Google 搜索引擎中的 amp 页面，则会添加以下类。

*   `amp-referrer-www-google-com`
*   `amp-referrer-google-com`
*   `amp-referrer-com`

同样，还有适用于 Twitter、Pinterest、Linkedin 等的课程。

## `amp-viewer`

`amp-viewer` 基本上会更改 amp url 以从 Google 缓存获取详细信息。如果您在 Google 搜索中搜索某些内容，显示的轮播将包含所有放大器页面。

当您点击它们时，它们会被重定向到以 Google url 作为前缀的 url。当用户在 `amp-viewer` 中并使用动态类查看页面时，将设置 `amp-viewer` 类。

![放大器查看器](img/0840ae37d56bac6019e646cab545fdd7.png)

当您单击 amp 页面时，地址栏中显示的 url 如下：

```text
https://www.google.co.in/amp/s/m.timesofindia.com/sports/cricket/india-in-australia/to-hell-with-the-nets-boys-need-rest-ravi-shastri/amp_articleshow/67022458.cms
```

![放大器查看器](img/3020557745310c9dd59675615ef2d701.png)

### 例子

```html
<!doctype html>
<html amp lang = "en">
   <head>
      <meta charset =  "utf-8">
      <script async src = "https://cdn.ampproject.org/v0.js"></script>
      <title>Google AMP - Dynamic Css Classes</title>
      <link rel = "canonical" href = "http://example.ampproject.org/article-metadata.html">
      <meta name = "viewport" content = "width = device-width,minimum-scale = 1,initial-scale = 1">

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
            body {
               -webkit-animation:none;-moz-animation:none;
               -ms-animation:none;animation:none
            }
         </style>
      </noscript>

      <script async custom-element = "amp-bind" 
         src = "https://cdn.ampproject.org/v0/amp-bind-0.1.js">
      </script>
      <script async custom-element = "amp-dynamic-css-classes" 
         src = "https://cdn.ampproject.org/v0/amp-dynamic-css-classes-0.1.js">
      </script>
      <link rel = "stylesheet" href = "https://cdnjs.cloudflare.com/ajax/libs/materialize/0.98.0/css/materialize.min.css">

      <style amp-custom>
         body:not(.amp-referrer-pinterest-com) .if-pinterest,
         body:not(.amp-referrer-ampbyexample-com) .if-ampbyexample,
         body:not(.amp-referrer-google-com) .if-google,
         body:not(.amp-referrer-twitter-com) .if-twitter,
         body:not(.amp-referrer-linkedin-com) .if-linkedin,
         body:not(.amp-referrer-localhost) .if-localhost {
            display: none;
         }
         body:not(.amp-viewer) .if-viewer,
            body.amp-viewer .if-not-viewer {
            display: none;
         }
         p {
            padding: 1rem;
            font-size:25px;
         }
      </style>
   </head>
   <body>
      <h3>Google AMP - Dynamic Css Classes</h3>
      <div>

         <p class = "if-pinterest">You were referred here or embedded by Pinterest!</p>
         <p class = "if-twitter">You were referred here or embedded by Twitter!</p>
         <p class = "if-google">You were referred here or embedded by Google!</p>
         <p class = "if-ampbyexample">You came here directly! Cool :)</p>
         <p class = "if-localhost">You came here directly! Cool :)</p>
      </div>
      <div>
         <p class = "if-not-viewer">Hey! You are not coming from amp viewer</p>
         <p class = "if-viewer">Hey! From amp viewer.</p>
      </div>
   </body>
</html>
```

### 输出

![amp 动态 CSS 类](img/bcaa2cfef44f0ea0b246f0eae731bed2.png)