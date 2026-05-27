# SVG - 描边

SVG 支持多种描边属性。以下是使用的主要笔划属性。

| 先生。 | 笔画类型及描述 |
| --- | --- |
| 1 | **笔划**- 定义任何元素的文本、线条或轮廓的颜色。 |
| 2 | **笔画宽度**- 定义任何元素的文本、线条或轮廓的厚度。 |
| 3 | **Stroke-linecap** - 定义任何路径的线条或轮廓的不同类型的结束。 |
| 4 | **Stroke-dasharray** - 用于创建虚线。 |

### 例子

*测试SVG.htm*

```html
<html>
   <title>SVG Stroke</title>
   <body>

      <h1>Sample SVG Stroke</h1>

      <svg width="800" height="800">
         <g>
            <text x="30" y="30" >Using stroke: </text>
            <path stroke="red" d="M 50 50 L 300 50" />
            <path stroke="green" d="M 50 70 L 300 70" />
            <path stroke="blue" d="M 50 90 L 300 90" />
         </g> 
      </svg>

   </body>
</html>
```

## 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用 Chrome/Firefox/Opera 直接查看 SVG 图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/stroke.htm](/svg/src/stroke.htm)

## 笔划宽度

```html
<html>
   <title>SVG Stroke</title>
   <body>

      <h1>Sample SVG Stroke</h1>

      <svg width="800" height="800">
         <text x="30" y="10" >Using stroke-width: </text>
         <path stroke-width="2" stroke="black" d="M 50 50 L 300 50" />
         <path stroke-width="4" stroke="black" d="M 50 70 L 300 70" />
         <path stroke-width="6" stroke="black" d="M 50 90 L 300 90" />
      </svg>

   </body>
</html>
```

## 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用 Chrome/Firefox/Opera 直接查看 SVG 图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/stroke1.htm](/svg/src/stroke1.htm)

## 笔划线帽

```html
<html>
   <title>SVG Stroke</title>
   <body>

      <h1>Sample SVG Stroke</h1>

      <svg width="800" height="800">
         <g>
            <text x="30" y="30" >Using stroke-linecap: </text>

            <path stroke-linecap="butt" stroke-width="6" 
            stroke="black" d="M 50 50 L 300 50" />

            <path stroke-linecap="round" stroke-width="6" 
            stroke="black" d="M 50 70 L 300 70" />

            <path stroke-linecap="square" stroke-width="6"
            stroke="black" d="M 50 90 L 300 90" />
         </g>
      </svg>

   </body>
</html>
```

## 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用 Chrome/Firefox/Opera 直接查看 SVG 图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/stroke2.htm](/svg/src/stroke2.htm)

## 笔划虚线数组

```html
<html>
   <title>SVG Stroke</title>
   <body>

      <h1>Sample SVG Stroke</h1>

      <svg width="800" height="800">
         <g>
            <text x="30" y="30" >Using stroke-dasharray: </text>

            <path stroke-dasharray="5,5" stroke-width="6" 
            stroke="black" d="M 50 50 L 300 50" />

            <path stroke-dasharray="10,10" stroke-width="6" 
            stroke="black" d="M 50 70 L 300 70" />

            <path stroke-dasharray="20,10,5,5,5,10" stroke-width="6" 
            stroke="black" d="M 50 90 L 300 90" />
         </g>
      </svg>

   </body>
</html>
```

## 输出

在 Chrome Web 浏览器中打开 `textSVG.htm`。您可以使用 Chrome/Firefox/Opera 直接查看 SVG 图像，无需任何插件。Internet Explorer 9 及更高版本还支持 SVG 图像渲染。

[/svg/src/stroke3.htm](/svg/src/stroke3.htm)