# HTML - 颜色

颜色对于为您的网站提供良好的外观和感觉非常重要。您可以使用 `<body>` 标记在页面级别指定颜色，也可以使用 `bgcolor` 属性为各个标记设置颜色。

`<body>` 标签具有以下属性，可用于设置不同的颜色 -

*   `bgcolor` - 设置页面背景的颜色。
*   `text` - 设置正文文本的颜色。
*   `alink` - 设置活动链接或选定链接的颜色。
*   `link` - 设置链接文本的颜色。
*   `vlink` - 设置访问过的链接的颜色- 即您已经单击的链接文本。

## HTML 颜色编码方法

有以下三种不同的方法可以在网页中设置颜色 -

*   **颜色名称**- 您可以直接指定颜色名称，如绿色、蓝色或红色。
*   **十六进制代码**- 表示构成颜色的红色、绿色和蓝色数量的六位代码。
*   **颜色小数或百分比值**- 该值使用 `rgb( )` 属性指定。

现在我们将一一看看这些配色方案。

## HTML 颜色 - 颜色名称

您可以直接指定颜色名称来设置文本或背景颜色。W3C 列出了 16 种基本颜色名称，将使用 HTML 验证器进行验证，但主要浏览器支持超过 200 种不同的颜色名称。

**注意**- 检查 HTML 颜色名称的完整列表[。](/html/html_color_names.htm)

### W3C 标准 16 色

以下是 W3C 标准 16 色名称列表，建议使用它们。

|  | 黑色的 |  | 灰色的 |  | 银 |  | 白色的 |
|  | 黄色的 |  | 酸橙 |  | 阿夸 |  | 紫红色 |
|  | 红色的 |  | 绿色的 |  | 蓝色的 |  | 紫色的 |
|  | 栗色 |  | 橄榄 |  | 海军 |  | 青色 |

### 例子

以下是通过颜色名称设置 HTML 标签背景的示例 -

[现场演示](http://tpcg.io/hhBogK)

```html
<!DOCTYPE html>
<html>

   <head>
      <title>HTML Colors by Name</title>
   </head>

   <body text = "blue" bgcolor = "green">
      <p>Use different color names for for body and table and see the result.</p>

      <table bgcolor = "black">
         <tr>
            <td>
               <font color = "white">This text will appear white on black background.</font>
            </td>
         </tr>
      </table>
   </body>

</html>
```

## HTML 颜色 - 十六进制代码

十六进制是颜色的 6 位表示形式。前两位（RR）代表红色值，接下来两位是绿色值（GG），最后一位是蓝色值（BB）。

十六进制值可以从任何图形软件（如 Adob​​e Photoshop、Paintshop Pro 或 MS Paint）中获取。

每个十六进制代码前面都会有一个井号或井号 `#`。以下是使用十六进制表示法的几种颜色的列表。

| 颜色 | 颜色十六进制 |
| --- | --- |
|  | `#000000` |
|  | `#FF0000` |
|  | `#00FF00` |
|  | `#0000FF` |
|  | `#FFFF00` |
|  | `#00FFFF` |
|  | `#FF00FF` |
|  | `#C0C0C0` |
|  | `#FFFFFF` |

### 例子

以下是通过十六进制颜色代码设置 HTML 标签背景的示例 -

[现场演示](http://tpcg.io/okFJIo)

```html
<!DOCTYPE html>
<html>

   <head>
      <title>HTML Colors by Hex</title>
   </head>

   <body text = "#0000FF" bgcolor = "#00FF00">
      <p>Use different color hexa for for body and table and see the result.</p>

      <table bgcolor = "#000000">
         <tr>
            <td>
               <font color = "#FFFFFF">This text will appear white on black background.</font>
            </td>
         </tr>
      </table>
   </body>

</html>
```

## HTML 颜色 - RGB 值

该颜色值是使用 `rgb( )` 属性指定的。该属性采用三个值，红色、绿色和蓝色各一个。该值可以是 0 到 255 之间的整数或百分比。

> **注意**- 所有浏览器都不支持颜色的 `rgb()` 属性，因此建议不要使用它。

以下是使用 RGB 值显示几种颜色的列表。

| 颜色 | 颜色 RGB |
| --- | --- |
|  | `RGB(0,0,0)` |
|  | `RGB(255,0,0)` |
|  | `RGB(0,255,0)` |
|  | `RGB(0,0,255)` |
|  | `RGB(255,255,0)` |
|  | `RGB(0,255,255)` |
|  | `RGB(255,0,255)` |
|  | `RGB(192,192,192)` |
|  | `RGB(255,255,255)` |

### 例子

以下是使用 `rgb()` 值通过颜色代码设置 HTML 标签背景的示例 -

[现场演示](http://tpcg.io/y7BemH)

```html
<!DOCTYPE html>
<html>

   <head>
      <title>HTML Colors by RGB code</title>
   </head>

   <body text = "rgb(0,0,255)" bgcolor = "rgb(0,255,0)">
      <p>Use different color code for for body and table and see the result.</p>

      <table bgcolor = "rgb(0,0,0)">
         <tr>
            <td>
               <font color = "rgb(255,255,255)">This text will appear white on black background.</font>
            </td>
         </tr>
      </table>
   </body>

</html>
```

## 浏览器安全颜色

以下是 216 种颜色的列表，这些颜色被认为是最安全且与计算机无关的颜色。这些颜色从十六进制代码 `000000` 到 `FFFFFF`，所有具有 256 调色板的计算机都支持它们。

| `000000` | `000033` | `000066` | `000099` | `0000CC` | `0000FF` |
| `003300` | `003333` | `003366` | `003399` | `0033CC` | `0033FF` |
| `006600` | `006633` | `006666` | `006699` | `0066CC` | `0066FF` |
| `009900` | `009933` | `009966` | `009999` | `0099CC` | `0099FF` |
| `00CC00` | `00CC33` | `00CC66` | `00CC99` | `00CCCC` | `00CCFF` |
| `00FF00` | `00FF33` | `00FF66` | `00FF99` | `00FFCC` | `00FFFF` |
| `330000` | `330033` | `330066` | `330099` | `3300CC` | `3300FF` |
| `333300` | `333333` | `333366` | `333399` | `3333CC` | `3333FF` |
| `336600` | `336633` | `336666` | `336699` | `3366CC` | `3366FF` |
| `339900` | `339933` | `339966` | `339999` | `3399CC` | `3399FF` |
| `33CC00` | `33CC33` | `33CC66` | `33CC99` | `33CCCC` | `33CCFF` |
| `33FF00` | `33FF33` | `33FF66` | `33FF99` | `33FFCC` | `33FFFF` |
| `660000` | `660033` | `660066` | `660099` | `6600CC` | `6600FF` |
| `663300` | `663333` | `663366` | `663399` | `6633CC` | `6633FF` |
| `666600` | `666633` | `666666` | `666699` | `6666CC` | `6666FF` |
| `669900` | `669933` | `669966` | `669999` | `6699CC` | `6699FF` |
| `66CC00` | `66CC33` | `66CC66` | `66CC99` | `66CCCC` | `66CCFF` |
| `66FF00` | `66FF33` | `66FF66` | `66FF99` | `66FFCC` | `66FFFF` |
| `990000` | `990033` | `990066` | `990099` | `9900CC` | `9900FF` |
| `993300` | `993333` | `993366` | `993399` | `9933CC` | `9933FF` |
| `996600` | `996633` | `996666` | `996699` | `9966CC` | `9966FF` |
| `999900` | `999933` | `999966` | `999999` | `9999CC` | `9999FF` |
| `99CC00` | `99CC33` | `99CC66` | `99CC99` | `99CCCC` | `99CCFF` |
| `99FF00` | `99FF33` | `99FF66` | `99FF99` | `99FFCC` | `99FFFF` |
| `CC0000` | `CC0033` | `CC0066` | `CC0099` | `CC00CC` | `CC00FF` |
| `CC3300` | `CC3333` | `CC3366` | `CC3399` | `CC33CC` | `CC33FF` |
| `CC6600` | `CC6633` | `CC6666` | `CC6699` | `CC66CC` | `CC66FF` |
| `CC9900` | `CC9933` | `CC9966` | `CC9999` | `CC99CC` | `CC99FF` |
| `CCCC00` | `CCCC33` | `CCCC66` | `CCCC99` | `CCCCCC` | `CCCCCC` |
| `CCFF00` | `CCFF33` | `CCFF66` | `CCFF99` | `CCFFCC` | `CCFFFF` |
| `FF0000` | `FF0033` | `FF0066` | `FF0099` | `FF00CC` | `FF00FF` |
| `FF3300` | `FF3333` | `FF3366` | `FF3399` | `FF33CC` | `FF33FF` |
| `FF6600` | `FF6633` | `FF6666` | `FF6699` | `FF66CC` | `FF66FF` |
| `FF9900` | `FF9933` | `FF9966` | `FF9999` | `FF99CC` | `FF99FF` |
| `FFCC00` | `FFCC33` | `FFCC66` | `FFCC99` | `FFCCCC` | `FFCCFF` |
| `FFFF00` | `FFFF33` | `FFFF66` | `FFFF99` | `FFFFCC` | `FFFFFF` |