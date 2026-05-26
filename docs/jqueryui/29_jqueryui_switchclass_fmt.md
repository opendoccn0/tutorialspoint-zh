# JqueryUI - Switch Class

## 概述

本章将讨论 **switchClass()** 方法，这是一个用于操作类的实用新方法。`switchClass()` 方法可以从一个 CSS 类切换到另一个 CSS 类，并为状态之间的过渡添加动画效果。

## 语法

### 在 jQueryUI 1.0 版本中添加

`switchClass()` 方法的基本语法如下：

```
.switchClass( removeClassName, addClassName [, duration ] [, easing ] [, complete ] )
```

| 序号 | 参数与描述 |
| :--- | :--- |
| 1 | **removeClassName** 这是一个字符串，表示要移除的 CSS 类名，或以空格分隔的类名列表。 |
| 2 | **addClassName** 这是一个字符串，表示要添加到每个匹配元素的 `class` 属性中的一个或多个类名（以空格分隔）。 |
| 3 | **duration** 这是一个数字或字符串，可选地提供 *slow*、*normal*、*fast* 之一，或以毫秒为单位的效果持续时间。如果省略，则由 `animate()` 方法确定默认值。其默认值为 *400*。 |
| 4 | **easing** 要传递给 `animate()` 方法的缓动函数名称。 |
| 5 | **complete** 这是一个回调方法，当效果对每个元素完成时调用。 |

### 在 jQueryUI 1.9 版本中添加

从 1.9 版本开始，此方法现在支持 *children* 选项，该选项也将为后代元素添加动画效果。

```
.switchClass( removeClassName, addClassName [, options ] )
```

| 序号 | 参数与描述 |
| :--- | :--- |
| 1 | **removeClassName** 这是一个字符串，表示要移除的 CSS 类名，或以空格分隔的类名列表。 |
| 2 | **addClassName** 这是一个字符串，表示要添加到每个匹配元素的 `class` 属性中的一个或多个类名（以空格分隔）。 |
| 3 | **options** 这表示所有动画设置。所有属性都是可选的。可能的值如下：<br> *   **duration** - 一个字符串或数字，决定动画运行的时长。其默认值为 *400*。<br> *   **easing** - 一个字符串，指示过渡使用哪个缓动函数。其默认值为 *swing*。可能的值请参见[此处](/jqueryui/jqueryui_easings.htm)。<br> *   **complete** - 这是一个回调方法，当效果对每个元素完成时调用。<br> *   **children** - 这是一个布尔值，表示动画是否还应应用于匹配元素的所有后代。<br> *   **queue** - 这是一个字符串/布尔值，指示是否将动画放入效果队列中。 |

## 示例

以下示例演示了 `switchClass()` 方法的使用。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Switch Class Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- CSS -->
      <style>
         .LargeClass {
            font-family: Arial;
            font-size: large;
            font-weight: bold;
            color: Red;
         }
         .NormalClass {
            font-family: Arial;
            font-size: small;
            font-weight: bold;
            color: Blue;
         }
      </style>

      <script>
         $(function() {
            $('#btnSwitch').click(function() {
               $(".NormalClass").switchClass("NormalClass","LargeClass",'fast');
               $(".LargeClass").switchClass("LargeClass","NormalClass",'fast');
               return false;
            });
         });
      </script>
   </head>

   <body>
      <div class = "NormalClass">
         Tutorials Point Rocks!!!
      </div>
      <div class = "NormalClass">
         Welcome to Tutorials Point!!!
      </div>
      <br />
      <input type = "button" id = "btnSwitch" value = "Switch Class" />
   </body>
</html>
```

让我们将上述代码保存在 HTML 文件 `switchclassexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它，您应该会看到以下输出。现在，您可以尝试查看效果：

`/jqueryui/src/switchclass_method.htm`

点击 *Switch Class* 按钮以查看类对框的影响。