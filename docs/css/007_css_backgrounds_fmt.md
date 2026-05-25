# CSS - 背景

本章教您如何设置各种 HTML 元素的背景。您可以设置元素的以下背景属性：

*   `background-color` 属性用于设置元素的背景颜色。
*   `background-image` 属性用于设置元素的背景图像。
*   `background-repeat` 属性用于控制背景中图像的重复。
*   `background-position` 属性用于控制图像在背景中的位置。
*   `background-attachment` 属性用于控制背景中图像的滚动。
*   `background` 属性用作指定许多其他背景属性的简写。

## 设置背景颜色

以下示例演示了如何设置元素的背景颜色。

[现场演示](http://tpcg.io/DjPt4l)

```html
<html>
   <head>
   </head>

   <body>
      <p style = "background-color:yellow;">
         This text has a yellow background color.
      </p>
   </body>
</html>
```

这将产生以下结果：

[/css/src/background.htm](/css/src/background.htm)

## 设置背景图片

我们可以通过调用本地存储的图像来设置背景图像，如下所示：

[现场演示](http://tpcg.io/zTzFoS)

```html
<html>
   <head>
      <style>
         body  {
            background-image: url("/css/images/css.jpg");
            background-color: #cccccc;
         }
      </style>
   </head>

   <body>
      <h1>Hello World!</h1>
   </body>
<html>
```

它将产生以下结果：

[/css/src/background1.htm](/css/src/background1.htm)

## 重复背景图像

以下示例演示了如果图像较小，如何重复背景图像。如果您不想重复图像，则可以对 `background-repeat` 属性使用 `no-repeat` 值，在这种情况下图像将仅显示一次。

默认情况下，`background-repeat` 属性将具有 `repeat` 值。

[现场演示](http://tpcg.io/V9zZtU)

```html
<html>
   <head>
      <style>
         body {
            background-image: url("/css/images/css.jpg");
            background-repeat: repeat;
         }
      </style>
   </head>

   <body>
      <p>Tutorials point</p>
   </body>
</html>
```

它将产生以下结果：

[/css/src/background2.htm](/css/src/background2.htm)

以下示例演示了如何垂直重复背景图像。

[现场演示](http://tpcg.io/y6EVME)

```html
<html>
   <head>
      <style>
         body {
            background-image: url("/css/images/css.jpg");
            background-repeat: repeat-y;
         }
      </style>
   </head>

   <body>
      <p>Tutorials point</p>
   </body>
</html>
```

它将产生以下结果：

[/css/src/background4.htm](/css/src/background4.htm)

以下示例演示如何水平重复背景图像。

[现场演示](http://tpcg.io/wlHE9n)

```html
<html>
   <head>
      <style>
         body {
            background-image: url("/css/images/css.jpg");
            background-repeat: repeat-x;
         }
      </style>
   </head>

   <body>
      <p>Tutorials point</p>
   </body>
</html>
```

它将产生以下结果：

[/css/src/background3.htm](/css/src/background3.htm)

## 设置背景图像位置

下面的示例演示如何将背景图像位置设置为距左侧 100 像素。

[现场演示](http://tpcg.io/RNI2lf)

```html
<html>
   <head>
      <style>
         body {
            background-image: url("/css/images/css.jpg");
            background-position:100px;
         }
      </style>
   </head>

   <body>
      <p>Tutorials point</p>
   </body>
</html>
```

它将产生以下结果：

[/css/src/background5.htm](/css/src/background5.htm)

下面的示例演示如何将背景图像位置设置为距左侧 100 像素、距顶部向下 200 像素。

[现场演示](http://tpcg.io/oqwQvk)

```html
<html>
   <head>
      <style>
         body {
            background-image: url("/css/images/css.jpg");
            background-position:100px 200px;
         }
      </style>
   </head>

   <body>
      <p>Tutorials point</p>
   </body>
</html>
```

它将产生以下结果：

[/css/src/background6.htm](/css/src/background6.htm)

## 设置背景附件

背景附件确定背景图像是固定的还是与页面的其余部分一起滚动。

下面的例子演示了如何设置固定背景图片。

[现场演示](http://tpcg.io/cBPDsy)

```html
<!DOCTYPE html>
<html>
   <head>
      <style>
         body {
            background-image: url('/css/images/css.jpg');
            background-repeat: no-repeat;
            background-attachment: fixed;
         }
      </style>
   </head>

   <body>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
   </body>
</html>
```

它将产生以下结果：

[/css/src/background7.htm](/css/src/background7.htm)

下面的例子演示了如何设置滚动背景图片。

[现场演示](http://tpcg.io/qWupRD)

```html
<!DOCTYPE html>
<html>
   <head>
      <style>
         body {
            background-image: url('/css/images/css.jpg');
            background-repeat: no-repeat;
            background-attachment: fixed;
            background-attachment:scroll;
         }
      </style>
   </head>

   <body>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
      <p>The background-image is fixed. Try to scroll down the page.</p>
   </body>
</html>
```

它将产生以下结果：

[/css/src/background8.htm](/css/src/background8.htm)

## 速记属性

您可以使用 `background` 属性一次设置所有背景属性。例如：

```html
<p style = "background:url(/images/pattern1.gif) repeat fixed;">
   This parapgraph has fixed repeated background image.
</p>
```