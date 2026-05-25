# D3.js - SVG 转换

SVG 提供了用于转换单个 SVG 形状元素或一组 SVG 元素的选项。SVG 变换支持**平移、缩放、旋转**和**倾斜**。让我们在本章中学习转变。

## SVG 转换简介

SVG 引入了一个新的属性 `transform` 来支持变换。可能的值是以下一项或多项，

*   **平移** - 有两个选项，`tx` 指沿 x 轴的平移，`ty` 指沿 y 轴的平移。例如 - `translate(30 30)`。
*   **Rotate** - 它需要三个选项，`angle` 指旋转角度，`cx` 和 `cy` 指 x 轴和 y 轴的旋转中心。如果未指定 `cx` 和 `cy`，则默认为坐标系的当前原点。例如 - `rotate(60)`。
*   **Scale** - 有两个选项，`sx` 指沿 x 轴的缩放因子，`sy` 指沿 y 轴的缩放因子。这里，`sy` 是可选的，如果未指定，则它采用 `sx` 的值。例如 - `scale(10)`。
*   **Skew (SkewX 和 SkewY)** - 它需要一个选项；`倾斜角度` 是指沿 x 轴（SkewX）的角度和沿 y 轴（SkewY）的角度。例如 - `skewx(20)`。

带有平移的 SVG 矩形的示例，描述如下 -

[现场演示](http://tpcg.io/Vfy1KD)
```html
<html>
   <head>
      <script type = "text/javascript" src = "https://d3js.org/d3.v4.min.js"></script>
   </head>

   <body>
      <svg width = "300" height = "300">
         <rect x = "20" 
            y = "20"
            width = "60"
            height = "60"
            fill = "green"
            transform = "translate(30 30)">
         </rect>
      </svg>
   </body>
</html>
```

上面的代码将产生以下结果。

[/d3js/src/svg_rectangle.htm](/d3js/src/svg_rectangle.htm)

可以使用空间作为分隔来为单个 SVG 元素指定多个转换。如果指定了多个值，则将按照指定的顺序一一应用转换。

[现场演示](http://tpcg.io/u1BCLn)
```html
<html>
   <head>
      <script type = "text/javascript" src = "https://d3js.org/d3.v4.min.js"></script>
   </head>

   <body>
      <svg width = "300" height = "300">
         <rect x = "20" 
            y = "20" 
            width = "60" 
            height = "60" 
            fill = "green" 
            transform = "translate(60 60) rotate(45)">
         </rect>
      </svg>
   </body>
</html>
```

上面的代码将产生以下结果。

[/d3js/src/svg_element.htm](/d3js/src/svg_element.htm)

转换也可以应用于 SVG 组元素。这使得能够转换 SVG 中定义的复杂图形，如下所述。

[现场演示](http://tpcg.io/cxArBt)
```html
<html>
   <head>
      <script type = "text/javascript" src = "https://d3js.org/d3.v4.min.js"></script>
   </head>

   <body>
      <svg width = "300" height = "300">
         <g transform = "translate(60,60) rotate(30)">
            <rect x = "20" 
               y = "20" 
               width = "60" 
               height = "30" 
               fill = "green">
            </rect>
            <circle cx = "0" 
               cy = "0" 
               r = "30" 
               fill = "red"/>
         </g>
      </svg>
   </body>
</html>
```

上面的代码将产生以下结果。

[/d3js/src/svg_group_element.htm](/d3js/src/svg_group_element.htm)

## 一个最小的例子

要创建 SVG 图像，尝试使用变换来缩放和旋转它，让我们按照下面给出的步骤操作。

**步骤 1** - 创建 SVG 图像并将宽度设置为 300 像素，高度设置为 300 像素。

```html
<svg width = "300" height = "300">
</svg>
```

**步骤 2** - 创建一个 SVG 组。

```html
<svg width = "300" height = "300">
   <g>
   </g>
</svg>
```

**步骤 3** - 创建一个长度为 60、高度为 30 的矩形并用绿色填充它。

```html
<svg width = "300" height = "300">
   <g>
      <rect x = "20" 
         y = "20" 
         width = "60" 
         height = "30" 
         fill = "green">
      </rect>
   </g>
</svg>
```

**步骤 4** - 创建一个半径为 30 的圆并用红色填充它。

```html
<svg width = "300" height = "300">
   <g>
      <rect x = "20" 
         y = "20" 
         width = "60" 
         height = "30" 
         fill = "green">
      </rect>
      <circle cx = "0" 
         cy = "0" 
         r = "30" 
         fill = "red"/>
   </g>
</svg>
```

**步骤 5** - 添加变换属性并添加平移和旋转，如下所示。

```html
<svg width = "300" height = "300">
   <g transform = "translate(60,60) rotate(30)">
      <rect x = "20" 
         y = "20" 
         width = "60" 
         height = "60" 
         fill = "green">
      </rect>
      <circle cx = "0" 
         cy = "0" 
         r = "30" 
         fill = "red"/>
   </g>
</svg>
```

**步骤 6** - 创建一个 HTML 文档 `svg_transform_rotate_group.html` 并集成上述 SVG，如下所述。

[现场演示](http://tpcg.io/XiZ8Lt)
```html
<!DOCTYPE html>
<html>
   <head>
      <script type = "text/javascript" src = "https://d3js.org/d3.v4.min.js"></script>
      <style>
         body { font-family: Arial; }
      </style>
   </head>

   <body>
      <div id = "svgcontainer">
         <svg width = "300" height = "300">
            <g transform = "translate(60,60) rotate(30)">
               <rect x = "20" 
                  y = "20" 
                  width = "60" 
                  height = "60" 
                  fill = "green">
               </rect>
               <circle cx = "0" 
                  cy = "0" 
                  r = "30" 
                  fill = "red"/>
            </g>
         </svg>
      </div>
   </body>
</html>
```

上面的代码将产生以下结果。

[/d3js/src/svg_transform_rotate_group.htm](/d3js/src/svg_transform_rotate_group.htm)

### 使用 D3.js 进行转换

要使用 D3.js 创建 SVG，请按照以下步骤操作。

**步骤 1** - 创建一个容器来保存 SVG 图像，如下所述。

```html
<div id = "svgcontainer"></div>
```

**步骤 2** - 创建 SVG 图像，如下所述。

```javascript
var width = 300;
var height = 300;
var svg = d3.select("#svgcontainer")
   .append("svg")
   .attr("width", width)
   .attr("height", height);
```

**步骤 3** - 创建 SVG 组元素并设置平移和旋转属性。

```javascript
var group = svg.append("g").attr("transform", "translate(60, 60) rotate(30)");
```

**步骤 4** - 创建一个 SVG 矩形并将其附加到组内。

```javascript
var rect = group
   .append("rect")
   .attr("x", 20)
   .attr("y", 20)
   .attr("width", 60)
   .attr("height", 30)
   .attr("fill", "green")
```

**步骤 5** - 创建一个 SVG 圆并将其附加到组内。

```javascript
var circle = group
   .append("circle")
   .attr("cx", 0)
   .attr("cy", 0)
   .attr("r", 30)
   .attr("fill", "red")
```

完整代码如下 -

[现场演示](http://tpcg.io/xLmnqQ)
```html
<!DOCTYPE html>
<html lang = "en">
   <head>
      <title>SVG rectangle</title>
      <script type = "text/javascript" src = "https://d3js.org/d3.v4.min.js"></script>
      <style>
         body { font-family: Arial; }
      </style>
   </head>

   <body>
      <div id = "svgcontainer"></div>
         <script language = "javascript">
            var width = 300;
            var height = 300;
            var svg = d3.select("#svgcontainer")
               .append("svg")
               .attr("width", width)
               .attr("height", height);

            var group = svg.append("g")
               .attr("transform", "translate(60, 60) rotate(30)");

            var rect = group.append("rect")
               .attr("x", 20)
               .attr("y", 20)
               .attr("width", 60)
               .attr("height", 30)
               .attr("fill", "green")

            var circle = group
               .append("circle")
               .attr("cx", 0)
               .attr("cy", 0)
               .attr("r", 30)
               .attr("fill", "red")
         </script>
      </div>
   </body>
</html>
```

上面的代码将产生以下结果。

[/d3js/src/transformation.htm](/d3js/src/transformation.htm)

## 变换库

D3.js 提供了一个单独的库来管理转换，无需手动创建转换属性。它提供了处理所有类型转换的方法。其中一些方法是 `transform()`、`translate()`、`scale()`、`rotate()` 等。您可以使用以下脚本在网页中包含 `d3-transform`。

```html
<script src = "http://d3js.org/d3.v4.min.js"></script>
<script src = "d3-transform.js"></script>
```

在上面的例子中，变换代码可以写成如下所示 -

```javascript
var my_transform = d3Transform()
   .translate([60, 60])
   .rotate(30);

var group = svg
   .append("g")
   .attr("transform", my_transform);
```