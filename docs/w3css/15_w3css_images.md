# W3.CSS - 图像

* * *

W3.CSS 提供了使用 w3-image 作为主类以美丽且有趣的方式显示图像的选项。

| 先生。没有。 | 类名和描述 |
| 1 | **w3-图像**表示没有任何边框的基本样式图像。 |
| 2 | **w3-圆**显示圆圈内的图像 |
| 3 | **w3-标题**用于将文本放在图像上。 |
| 4 | **w3卡**将图像绘制为卡片。 |

## 例子

### w3css_images.htm

[*现场演示*](http://tpcg.io/66jbcx) *```
<html>
   <head>
      <title>The W3.CSS Images</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel="stylesheet" href = "https://www.w3schools.com/lib/w3.css">
   </head>

   <body class = "w3-container">
      <h2>Images Demo</h2>
      <hr/>
      <h3>Simple Image</h3>
      <div class = "w3-image">
         <img src = "html5-mini-logo.jpg" alt = "html5">
      </div>

      <h3>Circled Image</h3>
      <div class = "w3-image">
         <img src = "html5-mini-logo.jpg" alt = "html5" class = "w3-circle">
      </div>

      <h3>Text over image</h3>
      <div class = "w3-image"><img src = "html5-mini-logo.jpg" alt = "html5">
         <div class = "w3-title w3-text-black">Learn HTML5</div>
      </div>

      <h3>Image as a card</h3>
      <div class = "w3-image">
         <img src = "html5-mini-logo.jpg" alt = "html5" class = "w3-card-4">
      </div>
   </body>
</html>

```

## 结果

验证结果。

[/w3css/src/w3css_images.htm](/w3css/src/w3css_images.htm)*