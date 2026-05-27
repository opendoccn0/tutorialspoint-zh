# SVG - 文档

`<text>` 元素用于绘制文本。

## 宣言

以下是 `<text>` 元素的语法声明。我们仅展示了主要属性。

```
<text
  x="x-cordinates"
  y="y-cordinates"

  dx="list of lengths"
  dy="list of lengths"

  rotate="list of numbers"
  textlength="length"
  lengthAdjust="spacing" >
</text>
```

## 属性

| 序号 | 属性及描述 |
|---|---|
| 1 | `x` - 字形的 x 轴坐标。 |
| 2 | `y` - 字形的 y 轴坐标。 |
| 3 | `dx` - 沿 x 轴移动。 |
| 4 | `dy` - 沿 y 轴移动。 |
| 5 | `rotate` - 应用于所有字形的旋转。 |
| 6 | `textlength` - 文本的渲染长度。 |
| 7 | `lengthAdjust` - 文本渲染长度的调整类型。 |

### 例子

*测试 `SVG.htm`*

```
<html>
   <title>SVG Text</title>
   <body>

      <h1>Sample SVG Text</h1>

      <svg width="800" height="800">
         <g>
            <text x="30" y="12" >Text: </text>
            <text x="30" y="30" fill="rgb(121,0,121)">WWW.TutorialsPoint.COM</text>
         </g> 
      </svg>

   </body>
</html>
```

### 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用Chrome/Firefox/Opera直接查看SVG图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/text.htm](/svg/src/text.htm)

## 带旋转的文本

```
<html>
   <title>SVG Text</title>
   <body>

      <h1>Sample SVG Text</h1>

      <svg width="800" height="800">
         <g>
            <text x="30" y="12" >Multiline Text: </text>
            <text x="30" y="30" fill="rgb(121,0,121)">WWW.TutorialsPoint.COM
            <tspan x="30" y="50" font-weight="bold">Simply Easy learning.</tspan>
            <tspan x="30" y="70">We teach just for free.</tspan>
            </text>
         </g>
      </svg>

   </body>
</html>
```

### 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用Chrome/Firefox/Opera直接查看SVG图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/text1.htm](/svg/src/text1.htm)

## 多行文本

```
<html>
   <title>SVG Text</title>
   <body>

      <h1>Sample SVG Text</h1>

      <svg width="570" height="100">
         <g>
            <text x="30" y="12" >Multiline Text: </text>
            <text x="30" y="30" fill="rgb(121,0,121)">WWW.TutorialsPoint.COM
               <tspan x="30" y="50" font-weight="bold">Simply Easy learning.</tspan>
               <tspan x="30" y="70">We teach just for free.</tspan>
            </text>
         </g>
      </svg>

   </body>
</html>
```

### 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用Chrome/Firefox/Opera直接查看SVG图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/text2.htm](/svg/src/text2.htm)

## 超链接文本

```
<html>
   <title>SVG Text</title>
   <body>

      <h1>Sample SVG Text</h1>

      <svg width="800" height="800">
         <g>
            <text x="30" y="10" >Text as Link: </text>

            <a xlink:href="http://www.tutorialspoint.com/svg/" target="_blank">
               <text font-family="Verdana" font-size="20"  x="30" y="30" 
               fill="rgb(121,0,121)">WWW.TutorialsPoint.COM</text>
            </a>
         </g>
      </svg>

   </body>
</html>
```

### 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用Chrome/Firefox/Opera直接查看SVG图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/text4.htm](/svg/src/text4.htm)