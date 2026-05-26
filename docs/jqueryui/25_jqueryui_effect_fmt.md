# jQueryUI - 效果

## effect()方法

本章将讨论`effect()`方法，它是用于管理jQueryUI视觉效果的方法之一。`effect()`方法将动画效果应用于元素，而无需显示或隐藏它。

### 句法

`effect()`方法具有以下语法 -

```
.effect( effect [, options ] [, duration ] [, complete ] )
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `effect` 这是一个字符串，指示要用于过渡的效果。 |
| 2 | `options` 这是Object类型，表示特定于效果的设置和缓动。此外，每个效果都有自己的一组选项，可以在表*jQueryUI Effects*中描述的多个效果中通用地指定这些选项。 |
| 3 | `duration` 其类型为Number或String，表示效果的毫秒数。它的默认值为`400`。 |
| 4 | `complete` 这是当该元素的效果完成时为每个元素调用的回调方法。 |

## jQueryUI 效果

下表描述了可以与`effects()`方法一起使用的各种效果 -

| 序号 | 效果及说明 |
| :--- | :--- |
| 1 | `blind` 以百叶窗的方式显示或隐藏元素：通过向下或向上移动底部边缘，或者向右或向左移动右边缘，具体取决于指定的*方向*和*模式*。 |
| 2 | `bounce` 使元素看起来在垂直或水平方向上弹跳，可以选择显示或隐藏元素。 |
| 3 | `clip` 通过将元素的相对边框移动到一起直到它们在中间相遇来显示或隐藏元素，反之亦然。 |
| 4 | `drop` 通过使其看起来像是落在页面上或从页面上掉落来显示或隐藏元素。 |
| 5 | `explode` 通过将元素分割成多个沿径向移动的片段来显示或隐藏元素，就像从页面内爆开一样。 |
| 6 | `fade` 通过调整元素的不透明度来显示或隐藏元素。这与核心淡入淡出效果相同，但没有选项。 |
| 7 | `fold` 通过向内或向外调整相对的边框来显示或隐藏元素，然后对另一组边框执行相同的操作。 |
| 8 | `highlight` 通过在显示或隐藏元素时暂时更改其背景颜色来引起对元素的注意。 |
| 9 | `puff` 在调整其不透明度的同时扩大或缩小元素。 |
| 10 | `pulsate` 在确保元素按指定显示或隐藏之前，打开和关闭调整元素的不透明度。 |
| 11 | `scale` 将元素扩展或收缩指定的百分比。 |
| 12 | `shake` 垂直或水平来回摇动元素。 |
| 13 | `size` 将元素大小调整为指定的宽度和高度。除了如何指定目标大小之外，与缩放类似。 |
| 14 | `slide` 移动元素，使其看起来滑入或滑出页面。 |
| 15 | `transfer` 对瞬态轮廓元素进行动画处理，使该元素看起来像是转移到另一个元素。大纲元素的外观必须通过`ui-effects-transfer`类或指定为选项的类的CSS规则定义。 |

## 例子

以下示例演示了`effect()`方法的使用，具有上表中列出的不同效果。

### 效果-摇动

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI effect Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- CSS -->
      <style>
         #box-1 {
            height: 100px;
            width: 100px;
            background: #b9cd6d;
         }
      </style>

      <script>
         $(document).ready(function() {
            $('#box-1').click(function() {
               $( "#box-1" ).effect( "shake", {
                  times: 10,
                  distance: 100
               }, 3000, function() {
                  $( this ).css( "background", "#cccccc" );
               });
            });
         });
      </script>
   </head>

   <body>
      <div id = "box-1">Click On Me</div>
   </body>
</html>
```

让我们将上面的代码保存在HTML文件`effectexample.htm`中，并在支持JavaScript的标准浏览器中打开它，您应该看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/effect_method.htm](/jqueryui/src/effect_method.htm)

### 效果-爆炸

```html
<!doctype html>
<html lang="en">
   <head>
      <meta charset="utf-8">
      <title>jQuery UI effect Example</title>
      <link href="https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel="stylesheet">
      <script src="https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src="https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- CSS -->
      <style>
         #box-2 {
            height: 100px;
            width: 100px;
            background: #b9cd6d;
         }
      </style>

      <script>
         $(document).ready(function() {
            $('#box-2').click(function() {
               $( "#box-2" ).effect({
                  effect: "explode",
                  easing: "easeInExpo",
                  pieces: 4,
                  duration: 5000
               });
            });
         });
      </script>
   </head>

   <body>
      <div id="box-2"></div>
   </body>
</html>
```

让我们将上面的代码保存在HTML文件`effectexample.htm`中，并在支持javascript的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/effect_explode.htm](/jqueryui/src/effect_explode.htm)