# jQuery UI - 位置

在本章中，我们将看到 jQuery UI 的实用方法之一，`position()` 方法。`position()` 方法允许您相对于另一个元素或鼠标事件定位一个元素。

jQuery UI 从 jQuery 核心扩展了 `.position()` 方法，让您能够以自然地向其他人描述元素的方式描述如何定位元素。您不再处理数字和数学，而是处理有意义的单词（例如左和右）和关系。

### 句法

以下是 `position()` 方法的语法 -

```
.position( options )
```

其中 `options` 是 Object 类型，并提供指定如何定位包装集的元素的信息。下表列出了可以与此方法一起使用的不同选项 -

| 序号 | 选项和说明 |
| :--- | :--- |
| 1 | **my**<br><br>此选项指定包装元素（正在重新定位的元素）的位置，以与目标元素或位置对齐。默认情况下它的值为 `center`。<br><br>其中两个值用于指定位置：`top`、`left`、`bottom`、`right` 和 `center`，以空格字符分隔，其中第一个值是水平值，第二个值是垂直值。指定的单个值被视为水平还是垂直取决于您使用的值（例如，`top` 被视为垂直，而 `right` 被视为水平）。<br><br>**例子**<br>```
top, or bottom right.
``` |
| 2 | **at**<br><br>此选项的类型为字符串，指定目标元素的位置，重新定位的元素将与该目标元素对齐。采用与 `my` 选项相同的值。默认情况下它的值为 `center`。<br><br>**例子**<br>```
"right", or "left center"
``` |
| 3 | **of**<br><br>这是 Selector 或 Element 或 jQuery 或 Event 类型。它标识要重新定位包装元素的目标元素，或包含用作目标位置的鼠标坐标的 Event 实例。默认情况下它的值为 `null`。<br><br>**例子**<br>```
#top-menu
``` |
| 4 | **collision**<br><br>该选项的类型为 String，指定当定位元素在任意方向延伸超出窗口时要应用的规则。默认情况下它的值为 `flip`。<br><br>接受两个（水平后跟垂直）以下值：<br><br>* `flip` - 将元素翻转到相对的一侧并再次运行碰撞检测以适应。如果两侧都不适合，则使用 center 作为后备。<br>* `fit` - 将元素保持在期望的方向，但调整位置使其能够适应。<br>* `flipfit` - 首先应用翻转逻辑，将元素放在允许更多元素可见的一侧。然后应用适应逻辑以确保尽可能多的元素可见。<br>* `none` - 禁用碰撞检测。<br><br>如果指定了单个值，则它适用于两个方向。<br><br>**例子**<br>```
"flip", "fit", "fit flip", "fit none"
``` |
| 5 | **using**<br><br>该选项是一个替代改变元素位置的内部函数的函数。使用单个参数调用每个包装元素，该参数由对象哈希组成，其中 `left` 和 `top` 属性设置为计算的目标位置，元素设置为函数上下文。默认情况下它的值为 `null`。<br><br>**例子**<br>```
{horizontal: "center", vertical: "left", important: "horizontal" }
``` |
| 6 | **within**<br><br>此选项是一个选择器或元素或 jQuery 元素，允许您指定哪个元素用作碰撞检测的边界框。如果您需要将定位元素包含在页面的特定部分中，这会派上用场。默认情况下它的值为 `window`。 |

## 例子

下面的例子演示了 `position` 方法的使用。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI position method Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

<!-- CSS -->
      <style>
         .positionDiv {
            position: absolute;
            width: 75px;
            height: 75px;
            background: #b9cd6d;
         }
         #targetElement {
            width: 300px;
            height: 500px;
            padding-top:50px;
         }
      </style>

<script>
         $(function() {
            // Position the dialog offscreen to the left, but centered vertically
            $( "#position1" ).position({
               my: "center",
               at: "center",
               of: "#targetElement"
            });
            $( "#position2" ).position({
               my: "left top",
               at: "left top",
               of: "#targetElement"
            });
            $( "#position3" ).position({
               my: "right-10 top+10",
               at: "right top",
               of: "#targetElement"
            });
            $( document ).mousemove(function( event ) {
               $( "#position4" ).position({
                  my: "left+3 bottom-3",
                  of: event,
                  collision: "fit"
               });
            });
         });
      </script>
   </head>

<body>
      <div id = "targetElement">
         <div class = "positionDiv" id = "position1">Box 1</div>
         <div class = "positionDiv" id = "position2">Box 2</div>
         <div class = "positionDiv" id = "position3">Box 3</div>
         <div class = "positionDiv" id = "position4">Box 4</div>
      </div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `positionmethodexample.htm` 中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/position_method.htm](/jqueryui/src/position_method.htm)

在这个例子中我们看到 -

*   Box 1 与 `#targetElement` div 元素的中心（水平和垂直）对齐。
*   Box 2 与 `#targetElement` div 元素的左上角（水平和垂直）对齐。
*   Box 3 显示在窗口的右上角，但保留一些填充以使消息更加突出。这是使用 `my` 或 `at` 的水平和垂直值完成的。
*   对于 Box 4，将 `of` 值设置为事件对象。这是与指针关联的事件，并随鼠标事件一起移动。