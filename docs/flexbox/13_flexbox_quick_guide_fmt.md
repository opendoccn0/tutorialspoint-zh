# Flexbox - Quick Guide

## Flexbox - Overview

层叠样式表（CSS）是一种简单的设计语言，旨在简化网页的呈现过程。CSS 处理网页的外观和感觉部分。

使用 CSS，您可以控制文本颜色、字体样式、段落间距、列的大小和布局方式、使用的背景图片或颜色、布局设计、针对不同设备和屏幕尺寸的显示变化以及其他各种效果。

为了确定框的位置和尺寸，在 CSS 中，您可以使用以下可用的布局模式之一：

*   **块级布局** - 此模式用于布局文档。
*   **行内布局** - 此模式用于布局文本。
*   **表格布局** - 此模式用于布局表格。
*   **定位布局** - 此模式用于定位元素。

所有这些模式都用于对齐特定元素，如文档、文本、表格等，然而，它们都没有提供布局复杂网站的完整解决方案。最初，这通常是通过结合浮动元素、定位元素和表格布局来完成的。但浮动只允许水平定位框。

## What is Flexbox?

除了上述模式之外，CSS3 提供了另一种布局模式——弹性盒子，通常称为 **Flexbox**。

使用此模式，您可以轻松地为复杂的应用程序和网页创建布局。与浮动不同，Flexbox 布局让您完全控制框的方向、对齐、顺序和大小。

## Features of Flexbox

以下是 Flexbox 布局的显著特性：

*   **方向** - 您可以以任何方向（如从左到右、从右到左、从上到下、从下到上）排列网页上的项目。
*   **顺序** - 使用 Flexbox，您可以重新排列网页内容的顺序。
*   **换行** - 如果网页内容的空间不一致（在单行中），您可以将它们换行到多行（水平和垂直方向）。
*   **对齐** - 使用 Flexbox，您可以相对于其容器对齐网页内容。
*   **调整大小** - 使用 Flexbox，您可以增大或减小页面中项目的大小以适应可用空间。

## Supporting browsers

以下是支持 Flexbox 的浏览器：

*   Chrome 29+
*   Firefox 28+
*   Internet Explorer 11+
*   Opera 17+
*   Safari 6.1+
*   Android 4.4+
*   iOS 7.1+

要在您的应用程序中使用 Flexbox，您需要使用 `display` 属性创建/定义一个弹性容器。

**用法**：

```
display: flex | inline-flex
```

此属性接受两个值：

*   `flex` - 生成一个块级弹性容器。
*   `inline-flex` - 生成一个行内弹性容器框。

现在，我们将通过示例看看如何使用 `display` 属性。

## Flex

将此值传递给 `display` 属性时，将创建一个块级弹性容器。它占据父容器（浏览器）的全部宽度。

以下示例演示了如何创建一个块级弹性容器。在这里，我们创建了六个不同颜色的框，并使用弹性容器来容纳它们。

[*Live Demo*](http://tpcg.io/v7rdJc)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .container{
         display:flex;
      }
      .box{
         font-size:35px;
         padding:15px;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果：

[/flexbox/src/flex_display.htm](/flexbox/src/flex_display.htm)

由于我们给 `display` 属性赋予了 `flex` 值，容器使用了父容器（浏览器）的宽度。

您可以通过给容器添加边框来观察这一点，如下所示。

```css
.container {
   display:flex;
   border:3px solid black;
}
```

它将产生以下结果：

[/flexbox/src/flex_display_border.htm](/flexbox/src/flex_display_border.htm)

## Inline flex

将此值传递给 `display` 属性时，将创建一个行内级弹性容器。它只占据内容所需的空间。

以下示例演示了如何创建一个行内弹性容器。在这里，我们创建了六个不同颜色的框，并使用行内弹性容器来容纳它们。

[*Live Demo*](http://tpcg.io/e89e13)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .container{
         display:inline-flex;
         border:3px solid black;
      }
      .box{
         font-size:35px;
         padding:15px;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果：

[/flexbox/src/flex_inline.htm](/flexbox/src/flex_inline.htm)

由于我们使用了行内弹性容器，它只占据了包裹其元素所需的空间。

`flex-direction` 属性用于指定弹性容器（弹性项目）的元素需要放置的方向。

**用法**：

```
flex-direction: row | row-reverse | column | column-reverse
```

此属性接受四个值：

*   `row` - 从左到右水平排列容器的元素。
*   `row-reverse` - 从右到左水平排列容器的元素。
*   `column` - 从左到右垂直排列容器的元素。
*   `column-reverse` - 从右到左垂直排列容器的元素。

现在，我们将通过几个示例来演示 `flex-direction` 属性的用法。

# Flex Direction 属性

## row

将此值传递给 `direction` 属性后，容器的元素会从左到右水平排列，如下所示。

![Row Direction.jpg](img/d893d836179adf05da3cb670280072bc.png)

以下示例演示了将值 `row` 传递给 `flex-direction` 属性的结果。这里，我们使用 `flex-direction` 值 `row` 创建了六个不同颜色的盒子。

[Live Demo](http://tpcg.io/SWEoXy)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:row;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/row_flex_direction.htm`

## row-reverse

将此值传递给 `direction` 属性后，容器的元素会从右到左水平排列，如下所示。

![Row Reverse.jpg](img/e3be730081bf442eff08e9f8eb2e3392.png)

以下示例演示了将值 `row-reverse` 传递给 `flex-direction` 属性的结果。这里，我们使用 `flex-direction` 值 `row-reverse` 创建了六个不同颜色的盒子。

[Live Demo](http://tpcg.io/7xdj0H)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:row-reverse;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/row_reverse_flex_direction.htm`

## column

将此值传递给 `direction` 属性后，容器的元素会从上到下垂直排列，如下所示。

![Column Direction.jpg](img/f1066ee14b05cb725d226dacd7fbfc1d.png)

以下示例演示了将值 `column` 传递给 `flex-direction` 属性的结果。这里，我们使用 `flex-direction` 值 `column` 创建了六个不同颜色的盒子。

[Live Demo](http://tpcg.io/lmVUOD)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:column;
      }
   </style>
   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/column_flex_direction.htm`

## column-reverse

将此值传递给 `direction` 属性后，容器的元素会从下到上垂直排列，如下所示。

![Direction Column Reverse.jpg](img/5834a872b2f42cadbc29fec19c6d8484.png)

以下示例演示了将值 `column-reverse` 传递给 `flex-direction` 属性的结果。这里，我们使用 `flex-direction` 值 `column-reverse` 创建了六个不同颜色的盒子。

[Live Demo](http://tpcg.io/b6JVbV)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:column-reverse;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/column_reverse_flex_direction.htm`

通常，当容器空间不足时，剩余的弹性项目会被隐藏，如下所示。

![Flex No Wrap Hide ](img/bf637050a2e933f68c50f5c755844f9a.png)

`flex-wrap` 属性用于指定控制弹性容器是单行还是多行。

**用法** −

```css
flex-wrap: nowrap | wrap | wrap-reverse
flex-direction: column | column-reverse
```

此属性接受以下值 −

*   `wrap` − 当空间不足时，容器的元素（弹性项目）将从上到下换行到额外的弹性行中。
*   `wrap-reverse` − 当空间不足时，容器的元素（弹性项目）将从下到上换行到额外的弹性行中。

现在，我们将通过示例了解如何使用 `wrap` 属性。

## wrap

将值 `wrap` 传递给 `flex-wrap` 属性后，容器的元素会从左到右水平排列，如下所示。

![Wrap](img/684545ccb76b68a387b2832da44c867f.png)

以下示例演示了将值 `wrap` 传递给 `flex-wrap` 属性的结果。这里，我们使用 `flex-direction` 值 `row` 创建了六个不同颜色的盒子。

[Live Demo](http://tpcg.io/bjZfM4)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:row;
         flex-wrap:wrap;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/flex_wrap.htm`

## wrap-reverse

将值`wrap-reverse`传递给属性`flex-wrap`时，容器的元素会从左到右水平排列，如下所示。

![Wrap Reverse](img/6ce15e8d7c5b41d71b9ab7a03779ed0a.png)

以下示例演示了将值`wrap-reverse`传递给`flex-wrap`属性的结果。这里，我们使用`flex-direction`值`row`创建了六个不同颜色的盒子。

[**Live Demo**](http://tpcg.io/zDLo38)
```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:row;
         flex-wrap:wrap-reverse;
      }
   </style>
   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/flex_wrap_reverse.htm`

## wrap (column)

将值`wrap`传递给属性`flex-wrap`，并将值`column`传递给属性`flex-direction`时，容器的元素会从左到右水平排列，如下所示。

![Wrap Column](img/a48082fe9413ebd206285f68da7b2f0e.png)

以下示例演示了将值`wrap`传递给`flex-wrap`属性的结果。这里，我们使用`flex-direction`值`column`创建了六个不同颜色的盒子。

[**Live Demo**](http://tpcg.io/nFZ57e)
```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:column;
         flex-wrap:wrap;
         height:100vh;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/flex_wrap_column.htm`

## wrap-reverse (column)

将值`wrap-reverse`传递给属性`flex-wrap`，并将值`column`传递给属性`flex-direction`时，容器的元素会从左到右水平排列，如下所示。

![Wrap Reverse Column](img/afc1c06e0a2f5eef9cfb6f0b5215a32b.png)

以下示例演示了将值`wrap-reverse`传递给`flex-wrap`属性的结果。这里，我们使用`flex-direction`值`column`创建了六个不同颜色的盒子。

[**Live Demo**](http://tpcg.io/jNv2zD)
```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
         width:100px;
      }
      .container{
         display:flex;
         border:3px solid black;
         flex-direction:column;
         flex-wrap:wrap-reverse;
         height:100vh;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/flex_wrap_reverse_column.htm`

通常，在排列弹性项目后，你会观察到容器中留下了一个额外的空间，如下所示。

`/flexbox/src/justify_start.htm`

使用属性`justify-content`，你可以通过按预期分配额外空间来沿主轴对齐内容。你也可以调整弹性项目的对齐方式，以防它们溢出行。

**用法** −
```css
justify-content: flex-start | flex-end | center | space-between | space-around| space-evenly;
```

此属性接受以下值 −

*   `flex-start` − 弹性项目被放置在容器的起始位置。
*   `flex-end` − 弹性项目被放置在容器的结束位置。
*   `center` − 弹性项目被放置在容器的中心，额外的空间在弹性项目的开始和结束处平均分配。
*   `space-between` − 额外的空间在弹性项目之间平均分配。
*   `space-around` − 额外的空间在弹性项目之间平均分配，使得容器边缘与其内容之间的空间是弹性项目之间空间的一半。

现在，我们将通过示例看看如何使用`justify-content`属性。

## flex-start

将此值传递给属性`justify-content`时，弹性项目被放置在容器的起始位置。

![Justify Flex Start](img/09595267d8b88a857a177abaec0234c6.png)

以下示例演示了将值`flex-start`传递给`justify-content`属性的结果。

[**Live Demo**](http://tpcg.io/7TMuKM)
```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         border:3px solid black;
         justify-content:flex-start;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/justify_start.htm`

## flex-end

将此值传递给属性`justify-content`时，弹性项目会被放置在容器的末端。

![Justify Flex End](img/a4758ef85d7415606951ad375d3a567e.png)

以下示例演示了将值`flex-end`传递给`justify-content`属性的结果。

[Live Demo](http://tpcg.io/KJsoBL)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         border:3px solid black;
         justify-content:flex-end;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/justify_end.htm](/flexbox/src/justify_end.htm)

## center

将此值传递给属性`justify-content`时，弹性项目会被放置在容器的中心，额外的空间在弹性项目的开始和结束处平均分布。

![Justify Flex Center](img/60c3082e22b24bb9f79fe592c91c228d.png)

以下示例演示了将值`center`传递给`justify-content`属性的结果。

[Live Demo](http://tpcg.io/2DedkS)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         border:3px solid black;
         justify-content:center;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/justify_center.htm](/flexbox/src/justify_center.htm)

## space-between

将此值传递给属性`justify-content`时，额外的空间会在弹性项目之间平均分布，使得任意两个弹性项目之间的空间相同，并且弹性项目的开始和结束接触容器的边缘。

![Justify Flex Space Between](img/0e4398f9854a7536336bd0e372238e07.png)

以下示例演示了将值`space-between`传递给`justify-content`属性的结果。

[Live Demo](http://tpcg.io/nA03LH)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         border:3px solid black;
         justify-content:space-between;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/justify_space_between.htm](/flexbox/src/justify_space_between.htm)

## space-around

将此值传递给属性`justify-content`时，额外的空间会在弹性项目之间平均分布，使得任意两个弹性项目之间的空间相同。但是，容器边缘与其内容（弹性项目的开始和结束）之间的空间是弹性项目之间空间的一半。

![Justify Flex Space Around](img/47b7a8cdb7431e2b9ac73e1b47f08024.png)

以下示例演示了将值`space-around`传递给`justify-content`属性的结果。

[Live Demo](http://tpcg.io/LJ2G04)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         border:3px solid black;
         justify-content:space-around;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/justify_space_around.htm](/flexbox/src/justify_space_around.htm)

## space-evenly

将此值传递给属性`justify-content`时，额外的空间会在弹性项目之间平均分布，使得任意两个弹性项目之间的空间相同（包括到边缘的空间）。

![Justify Flex Space Evenly](img/918906122237fd8becd6050643001bd8.png)

以下示例演示了将值`space-evenly`传递给`justify-content`属性的结果。

[Live Demo](http://tpcg.io/NoWvxK)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         border:3px solid black;
         justify-content:space-evenly;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/justify_space_evenly.htm](/flexbox/src/justify_space_evenly.htm)

## align-items

`align-items`属性与`justify-content`类似。但在这里，项目是沿着交叉轴（垂直方向）对齐的。

**用法** −

```css
align-items: flex-start | flex-end | center | baseline | stretch;
```

此属性接受以下值 −

*   `flex-start` − 弹性项目在容器顶部垂直对齐。
*   `flex-end` − 弹性项目在容器底部垂直对齐。
*   `center` − 弹性项目在容器中心垂直对齐。
*   `stretch` − 弹性项目垂直对齐，以填充容器的整个垂直空间。
*   `baseline` − 弹性项目对齐，使其文本的基线沿一条水平线对齐。

## flex-start

将此值传递给 `align-items` 属性后，弹性项目会在容器顶部垂直对齐。

![Align Start](img/14a2f498b7d089372c8c6d6818c1f059.png)

以下示例演示了将值 `flex-start` 传递给 `align-items` 属性的结果。

[*Live Demo*](http://tpcg.io/NvQ8od)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         align-items:flex-start;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/align_items_start.htm](/flexbox/src/align_items_start.htm)

## flex-end

将此值传递给 `align-items` 属性后，弹性项目会在容器底部垂直对齐。

![Align End](img/c2d6d2dff6987fffce84b1f71ea8e920.png)

以下示例演示了将值 `flex-end` 传递给 `align-items` 属性的结果。

[*Live Demo*](http://tpcg.io/NDSndC)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         align-items:flex-end;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/align_items_end.htm](/flexbox/src/align_items_end.htm)

## center

将此值传递给 `align-items` 属性后，弹性项目会在容器中心垂直对齐。

![Align Center](img/4e7bd42d620596cacacd7243cca8297a.png)

以下示例演示了将值 `flex-center` 传递给 `align-items` 属性的结果。

[*Live Demo*](http://tpcg.io/HN9Aej)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         align-items:center;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/align_items_center.htm](/flexbox/src/align_items_center.htm)

## stretch

将此值传递给 `align-items` 属性后，弹性项目会垂直拉伸以填满容器的整个垂直空间。

![Align Stretch](img/0f454ca426ce2f278912da7cc8111bce.png)

以下示例演示了将值 `stretch` 传递给 `align-items` 属性的结果。

[*Live Demo*](http://tpcg.io/cX8F8R)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         align-items:stretch;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/align_items_stretch.htm](/flexbox/src/align_items_stretch.htm)

## baseline

将此值传递给 `align-items` 属性后，弹性项目会按照其文本的基线沿一条水平线对齐。

以下示例演示了将值 `baseline` 传递给 `align-items` 属性的结果。

[*Live Demo*](http://tpcg.io/lTMwUW)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:35px;
         padding:15px;
      }
      .container{
         display:flex;
         height:100vh;
         align-items:baseline;
      }
   </style>

   <body>
      <div class = "container">
      <div class = "box box1">One</div>
      <div class = "box box2">two</div>
      <div class = "box box3">three</div>
      <div class = "box box4">four</div>
      <div class = "box box5">five</div>
      <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/align_items_baseline.htm](/flexbox/src/align_items_baseline.htm)

如果弹性容器有多行（当 `flex-wrap: wrap` 时），`align-content` 属性定义了容器内每一行的对齐方式。

**用法** −

```css
align-content: flex-start | flex-end | center | space-between | space-around | stretch;
```

此属性接受以下值 −

*   `stretch` − 内容中的行将拉伸以填充剩余空间。
*   `flex-start` − 内容中的所有行都打包在容器的起始位置。
*   `flex-end` − 内容中的所有行都打包在容器的结束位置。
*   `center` − 内容中的所有行都打包在容器的中心位置。
*   `space-between` − 额外的空间均匀分布在行之间。
*   `space-around` − 额外的空间均匀分布在行之间，每行周围空间相等（包括第一行和最后一行）。

## center

将这个值传递给`align-content`属性时，所有行都会打包在容器的中心。

![Flex Align Content - Center](img/731e6c8894f3a7ba6c7aa59b51b01278.png)

以下示例演示了将值`center`传递给`align-content`属性的结果。

[Live Demo](http://tpcg.io/x0tMEP)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:25px;
         padding:15px;
         width:43%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:center;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/align_content_center.htm`

## flex-start

将这个值传递给`align-content`属性时，所有行都会打包在容器的起始位置。

![Flex Align Content - Start](img/ccf42bd895eb430427678bdc242e6e60.png)

以下示例演示了将值`flex-start`传递给`align-content`属性的结果。

[Live Demo](http://tpcg.io/wQzrlO)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:flex-start;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/align_content_start.htm`

## flex-end

将这个值传递给`align-content`属性时，所有行都会打包在容器的结束位置。

![Flex Align Content - End](img/339d7d2897f4ae8c7071a53088146ce9.png)

以下示例演示了将值`flex-end`传递给`align-content`属性的结果。

[Live Demo](http://tpcg.io/VYdhuJ)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:flex-end;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/align_content_end.htm`

## stretch

将这个值传递给`align-content`属性时，行将会拉伸以填充剩余空间。

![Flex Align Content - Stretch](img/9a06496aa77ec27bbea15e0b5b4ea8b1.png)

以下示例演示了将值`stretch`传递给`align-content`属性的结果。

[Live Demo](http://tpcg.io/cN74Kr)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:25px;
         padding:15px;
         width:40;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:stretch;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/align_content_stretch.htm`

## space-around

将这个值传递给`align-content`属性时，额外的空间会均匀地分布在行之间，每行周围都有相等的空间（包括第一行和最后一行）。

![Flex Align Content - Space Around](img/4ad1f0935bbbc2a0b7fe872150789d8b.png)

以下示例演示了将值`space-around`传递给`align-content`属性的结果。

[Live Demo](http://tpcg.io/3QIo2j)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:space-around;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

`/flexbox/src/align_content_space_around.htm`

## space-between

将此值传递给 `align-content` 属性后，额外的空间会在行与行之间均匀分布，其中第一行位于顶部，最后一行位于容器底部。

![Flex Align Content - Space Between](img/73c9383e365c7ee781a8e3820653448a.png)

以下示例演示了将值 `space-between` 传递给 `align-content` 属性的结果。

[Live Demo](http://tpcg.io/9V0WC3)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red;}
      .box4{background:magenta;}
      .box5{background:yellow;}
      .box6{background:pink;}

      .box{
         font-size:25px;
         padding:15px;
         width:40%;
      }
      .container{
         display:flex;
         height:100vh;
         flex-wrap:wrap;
         align-content:space-between;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/align_content_space_between.htm](/flexbox/src/align_content_space_between.htm)

## flex-order

`flex-order` 属性用于定义 flexbox 项目的顺序。

以下示例演示了 `order` 属性。这里我们创建了六个带有标签 one, two, three, four, five, six 的彩色方框，按相同顺序排列，然后使用 `flex-order` 属性将它们重新排序为 one, two, five, six, three, four。

[Live Demo](http://tpcg.io/cOmnei)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box{
         font-size:35px;
         padding:15px;
      }
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red; order:1}
      .box4{background:magenta; order:2}
      .box5{background:yellow;}
      .box6{background:pink;}

      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:rows;
         flex-wrap:wrap;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/flex_ordering.htm](/flexbox/src/flex_ordering.htm)

### 负值排序

你也可以为 `order` 赋予负值，如下所示。

[Live Demo](http://tpcg.io/JgS8gv)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box{
         font-size:35px;
         padding:15px;
      }
      .box1{background:green;}
      .box2{background:blue;}
      .box3{background:red; order:-1}
      .box4{background:magenta; order:-2}
      .box5{background:yellow;}
      .box6{background:pink;}

      .container{
         display:inline-flex;
         border:3px solid black;
         flex-direction:row;
         flex-wrap:wrap;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
         <div class = "box box4">four</div>
         <div class = "box box5">five</div>
         <div class = "box box6">six</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/flex_negative_ordering.htm](/flexbox/src/flex_negative_ordering.htm)

## flex-basis

我们使用 `flex-basis` 属性来定义在分配空间之前 flex 项目的默认大小。

以下示例演示了 `flex-basis` 属性的用法。这里我们创建了三个彩色方框，并将它们的大小固定为 150 px。

[Live Demo](http://tpcg.io/hAj2tN)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box{
         font-size:15px;
         padding:15px;
      }
      .box1{background:green; flex-basis:150px; }
      .box2{background:blue; flex-basis:150px;}
      .box3{background:red; flex-basis:150px;}

      .container{
         display:flex;
         height:100vh;
         align-items:flex-start;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/flex_basis.htm](/flexbox/src/flex_basis.htm)

## flex-grow

我们使用 `flex-grow` 属性来设置 `flex-grow` 因子。当容器中有剩余空间时，它指定了特定的 flex 项目应该增长多少。

[Live Demo](http://tpcg.io/GtPrRz)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box{
         font-size:15px;
         padding:15px;
      }
      .box1{background:green; flex-grow:10; flex-basis:100px; }
      .box2{background:blue; flex-grow:1; flex-basis:100px; }
      .box3{background:red; flex-grow:1; flex-basis:100px; }

      .container{
         display:flex;
         height:100vh;
         align-items:flex-start;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/flex_grow.htm](/flexbox/src/flex_grow.htm)

## flex-shrink

我们使用 `flex-shrink` 属性来设置 flex 的 `shrink-factor`。当容器中没有足够的空间时，它指定了 flex 项目应该收缩多少。

[Live Demo](http://tpcg.io/kdkJoa)

```html
<!doctype html>
<html lang = "en">
   <style>
      .box{
         font-size:15px;
         padding:15px;
      }
      .box1{background:green; flex-basis:200px; flex-shrink:10}
      .box2{background:blue; flex-basis:200px; flex-shrink:1}
      .box3{background:red; flex-basis:200px; flex-shrink:1}

      .container{
         display:flex;
         height:100vh;
         align-items:flex-start;
      }
   </style>

   <body>
      <div class = "container">
         <div class = "box box1">One</div>
         <div class = "box box2">two</div>
         <div class = "box box3">three</div>
      </div>
   </body>
</html>
```

它将产生以下结果 −

[/flexbox/src/flex_shrink.htm](/flexbox/src/flex_shrink.htm)

## flex

有一个简写属性可以同时设置这三个属性的值；它被称为 `flex`。使用此属性，你可以一次性设置 `flex-grow`、`flex-shrink` 和 `flex-basis` 的值。以下是此属性的语法。

```css
.item {
   flex: none | [ <'flex-grow'> <'flex-shrink'>? || <'flex-basis'> ]
}
```

此属性类似于 `align-items`，但在这里，它应用于单个 flex 项目。

**用法** −

```css
align-self: auto | flex-start | flex-end | center | baseline | stretch;
```

此属性接受以下值 −

*   `flex-start` − flex 项目将在容器顶部垂直对齐。
*   `flex-end` − flex 项目将在容器底部垂直对齐。
*   `center` − flex 项目将在容器中心垂直对齐。
*   `stretch` − flex 项目将垂直对齐，以填充容器的整个垂直空间。