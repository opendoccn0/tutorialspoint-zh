# jQueryUI - 可拖动

jQueryUI 提供了`draggable()`方法来使任何 DOM 元素可拖动。一旦元素可拖动，您就可以通过用鼠标单击该元素并将其拖动到视口中的任意位置来移动该元素。

## 句法

`draggable()`方法可以以两种形式使用：

*   `$(selector, context).draggable(options)`方法
*   `$(selector, context).draggable("action", [params])`方法

### `$(selector, context).draggable(options)` 方法

`draggable(options)`方法声明一个 HTML 元素可以在 HTML 页面中移动。`options`参数是一个对象，它指定所涉及元素的 Behave。

#### 句法

```
$(selector, context).draggable(options);
```

您可以使用 Javascript 对象一次提供一个或多个选项。如果要提供多个选项，那么您将使用逗号分隔它们，如下所示：

```
$(selector, context).draggable({option1: value1, option2: value2..... });
```

下表列出了可以与此方法一起使用的不同选项：

| 序号 | 选项和说明 |
| :--- | :--- |
| 1 | **addClasses**<br>如果此选项设置为`false`，它将阻止`ui-draggable`类添加到所选 DOM 元素列表中。默认情况下它的值为`true`。<br>**句法**<br>```$(".selector").draggable({ addClasses: false });``` |
| 2 | **appendTo**<br>指定拖动时应将可拖动帮助器附加到的元素。默认情况下它的值为`"parent"`。<br>**句法**<br>```$(".selector").draggable({ appendTo: "body"});``` |
| 3 | **axis**<br>此选项限制拖动到水平 (x) 或垂直 (y) 轴。可能的值：`"x"`、`"y"`。<br>**句法**<br>```$(".selector").draggable({ axis: "x" });``` |
| 4 | **cancel**<br>您可以使用此选项来防止从指定元素开始拖动。默认情况下，其值为`"input,textarea,button,select,option"`。<br>**句法**<br>```$(".selector").draggable({ cancel: ".title" });``` |
| 5 | **connectToSortable**<br>您可以使用此选项来指定其元素可互换的列表。在放置结束时，该元素是列表的一部分。默认情况下其值为`false`。<br>**句法**<br>```$(".selector").draggable({ connectToSortable: "#my-sortable" });``` |
| 6 | **containment**<br>将拖动限制在指定元素或区域的范围内。默认情况下其值为`false`。<br>**句法**<br>```$(".selector").draggable({ containment: "parent" });``` |
| 7 | **cursor**<br>指定元素移动时光标的 CSS 属性。它代表鼠标指针的形状。默认情况下，其值为`"auto"`。其他可能的值包括：`"crosshair"`、`"default"`、`"pointer"`、`"move"`、`"e-resize"`、`"ne-resize"`、`"nw-resize"`、`"n-resize"`、`"se-resize"`、`"sw-resize"`、`"s-resize"`、`"w-resize"`、`"text"`、`"wait"`、`"help"`。<br>**句法**<br>```$(".selector").draggable({ cursor: "crosshair" });``` |
| 8 | **cursorAt**<br>设置拖动助手相对于鼠标光标的偏移。坐标可以使用一个或两个键的组合以散列形式给出：`{top, left, right, bottom}`。默认情况下其值为`false`。<br>**句法**<br>```$(".selector").draggable({ cursorAt: { left: 5 } });``` |
| 9 | **delay**<br>延迟（以毫秒为单位），之后考虑鼠标的第一次移动。位移可能会在该时间之后开始。默认情况下其值为`0`。<br>**句法**<br>```$(".selector").draggable({ delay: 300 });``` |
| 10 | **disabled**<br>设置为`true`时，将禁用移动项目的功能。除非启用此功能（使用`draggable("enable")`指令），否则无法移动项目。默认情况下其值为`false`。<br>**句法**<br>```$(".selector").draggable({ disabled: true });``` |
| 11 | **distance**<br>在考虑位移之前鼠标必须移动的像素数。默认情况下其值为`1`。<br>**句法**<br>```$(".selector").draggable({ distance: 10 });``` |
| 12 | **grid**<br>将拖动助手捕捉到网格，每个 x 和 y 像素。该数组必须采用 `[ x, y ]` 形式。默认情况下其值为`false`。<br>**句法**<br>```$(".selector").draggable({ grid: [ 50, 20 ] });``` |
| 13 | **handle**<br>如果指定，则限制从开始拖动，除非在指定元素上发生鼠标按下。默认情况下其值为`false`。 |

If specified, restricts dragging from starting unless the mousedown occurs on the specified element(s). By default its value is `"false"`.

## Option - helper

Allows for a helper element to be used for dragging display. By default its value is `"original"`.

**Syntax**

```
$(".selector").draggable(
   { helper: "clone" }
);
```

## Option - iframeFix

Prevent iframes from capturing the `mousemove` events during a drag. By default its value is `"false"`.

**Syntax**

```
$(".selector").draggable(
   { iframeFix: true }
);
```

## Option - opacity

Opacity of the element moved when moving. By default its value is `"false"`.

**Syntax**

```
$(".selector").draggable(
   {  opacity: 0.35 }
);
```

## Option - refreshPositions

If set to `true`, all droppable positions are calculated on every `mousemove`. By default its value is `"false"`.

**Syntax**

```
$(".selector").draggable(
   { refreshPositions: true }
);
```

## Option - revert

Indicates whether the element is moved back to its original position at the end of the move. By default its value is `"false"`.

**Syntax**

```
$(".selector").draggable(
   { revert: true }
);
```

## Option - revertDuration

Duration of displacement (in milliseconds) after which the element returns to its original position (see `options.revert`). By default its value is `"500"`.

**Syntax**

```
$(".selector").draggable(
   { revertDuration: 200 }
);
```

## Option - scope

Used to group sets of draggable and droppable items, in addition to droppable's `accept` option. By default its value is `"default"`.

**Syntax**

```
$(".selector").draggable(
   { scope: "tasks" }
);
```

## Option - scroll

When set to `true` (the default), the display will scroll if the item is moved outside the viewable area of the window. By default its value is `"true"`.

**Syntax**

```
$(".selector").draggable(
   { scroll: false }
);
```

## Option - scrollSensitivity

Indicates how many pixels the mouse must exit the window to cause scrolling of the display. By default its value is `"20"`.

**Syntax**

```
$(".selector").draggable(
   { scrollSensitivity: 100 }
);
```

## Option - scrollSpeed

Indicates the scrolling speed of the display once scrolling begins. By default its value is `"20"`.

**Syntax**

```
$(".selector").draggable(
   { scrollSpeed: 100 }
);
```

## Option - snap

Adjusts the display of the item being moved on other elements (which are flown). By default its value is `"false"`.

**Syntax**

```
$(".selector").draggable(
   { snap: true }
);
```

## Option - snapMode

Specifies how the adjustment should be made between the moved element and those indicated in `options.snap`. By default its value is `"both"`.

**Syntax**

```
$(".selector").draggable(
   { snapMode: "inner" }
);
```

## Option - snapTolerance

Maximum number of pixels in the difference in position necessary to establish the adjustment. By default its value is `"20"`.

**Syntax**

```
$(".selector").draggable(
   { snapTolerance: 30 }
);
```

## Option - stack

Controls the `z-index` of the set of elements that match the selector, always brings the currently dragged item to the front. Very useful in things like window managers. By default its value is `"false"`.

**Syntax**

```
$(".selector").draggable(
   { stack: ".products"  }
);
```

## Option - zIndex

`z-index` for the helper while being dragged. By default its value is `"false"`.

**Syntax**

```
$(".selector").draggable(
   { zIndex: 100 }
);
```

以下部分将向您展示拖动功能的一些工作示例。

### 默认功能

以下示例演示了一个不向 `draggable()` 方法传递任何参数的 `draggable` 功能的简单示例。

```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css" 
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         #draggable { width: 150px; height: 150px; padding: 0.5em; background:#eee;}
      </style>

      <script>
         $(function() {
            $( "#draggable" ).draggable();
         });
      </script>
   </head>

   <body>
      <div id = "draggable" class = "ui-widget-content">
         <p>Drag me !!!</p>
      </div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `Dragexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它。您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/draggable_method.htm](/jqueryui/src/draggable_method.htm)

### 使用禁用、距离和延迟

下面的示例展示了 JqueryUI 的拖动功能中三个重要选项 **（a）禁用（b）延迟** 和 **（c）距离** 的用法。

```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>
   </head>

   <body>
      <div id = "div1" style = "border:solid 1px;background-color:gainsboro;">
         <span>You can't move me!</span><br /><br />
      </div>
      <div id = "div2" style = "border:solid 1px;background-color:grey;">
         <span>
            Dragging will start only after you drag me for 50px
         </span>
         <br /><br />
      </div>
      <div id = "div3" style = "border:solid 1px;background-color:gainsboro;">
         <span>
            You have to wait for 500ms for dragging to start!
         </span>
         <br /><br />
      </div>

      <script>
         $("#div1 span").draggable (
            { disabled: true }
         );
         $("#div2 span").draggable (
            { distance: 50 }
         );
         $("#div3 span").draggable (
            { delay: 500 }
         );
      </script>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `Dragexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它，您应该看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/disable_distance_delay.htm](/jqueryui/src/disable_distance_delay.htm)

### 限制运动

下面的示例展示了如何使用`JqueryUI`的拖动功能中的包含选项来限制屏幕上元素的移动。

```html
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>
   </head>

   <body>
      <div id = "div4" style = "border:solid 1px;background-color:gainsboro;">
         <span>You can drag me only within this div.</span><br /><br />
      </div>
      <div id = "div5" style = "border:solid 1px;background-color:grey;">
         <span>You can drag me only along x axis.</span><br /><br />
      </div>

      <script>
         $("#div4 span").draggable ({
            containment : "#div4"
         });
         $("#div5 span").draggable ({
            axis : "x"
         });
      </script>
   </body>
</html>
```

让我们将上面的代码保存在HTML文件`Dragexample.htm`中，并在支持JavaScript的标准浏览器中打开它。它应该产生以下输出。现在，您可以使用输出 -

[/jqueryui/src/constrain_movement.htm](/jqueryui/src/constrain_movement.htm)

这里，`<span>`元素被阻止超出ID为`div4`的`<div>`。您还可以使用值为`"x"`或`"y"`的选项`轴`对垂直或水平运动施加约束，这也得到了演示。

### 通过复制来移动内容

以下示例演示如何移动作为所选元素的克隆的项目。这是使用带有值`clone`的选项`helper`完成的。

```html
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>
   </head>

   <body>
      <div id = "div6" style = "border:solid 1px;background:#eee; height:50px;">
         <span>You can duplicate me....</span>
      </div>

      <script>
         $("#div6 span").draggable ({
            helper : "clone"
         });
      </script>
   </body>
</html>
```

让我们将上面的代码保存在HTML文件`Dragexample.htm`中，并在支持JavaScript的标准浏览器中打开它，您还必须看到以下输出 -

[/jqueryui/src/content_by_duplicating.htm](/jqueryui/src/content_by_duplicating.htm)

正如您所看到的，当拖动第一个元素时，只有克隆的元素移动，而原始项目保持不变。如果释放鼠标，克隆的元素就会消失，而原始项目仍位于其原始位置。

### 获取当前期权价值

以下示例演示了如何在脚本执行期间随时获取任何选项的值。这里我们将读取执行时设置的`cursor`和`cursorAt`选项的值。以类似的方式，您可以获得任何其他可用选项的价值。

```html
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>
   </head>

   <body>
      <div id = "divX" style = "border:solid 1px;background:#eee; height:50px;">
         <span>Click anywhere on me to see cursor type...</span>
      </div>

      <script>
         /* First make the item draggable */
         $("#divX span").draggable();

         $("#divX span").bind('click', function( event ) {
            var cursor = $( "#divX span" ).draggable( "option", "cursor" );
            var cursorAt = $( "#divX span" ).draggable( "option", "cursorAt" );
            alert("Cursor type - " + cursor + ", cursorAt - " + cursorAt);
         });
      </script>
   </body>
</html>
```

让我们将上面的代码保存在HTML文件`Dragexample.htm`中，并在支持JavaScript的标准浏览器中打开它，您还必须看到以下输出 -

[/jqueryui/src/current_option_value.htm](/jqueryui/src/current_option_value.htm)

## `$(selector, context).draggable("action", [params])` 方法

`Draggable (action, params)`方法可以对可移动元素执行操作，例如防止位移。该`操作`在第一个参数中指定为字符串，并且可以根据给定的操作提供一个或多个`参数（可选）`。

> 基本上，这里的操作什么都不是，只是我们可以以字符串形式使用的jQuery方法。

### 句法

```javascript
$(selector, context).draggable ("action", [params]);
```

下表列出了此方法的操作 -

| 序号 | 动作与描述 |
| :--- | :--- |
| 1 | **`destroy()`** <br> 完全移除拖动功能。元素将不再可移动。这将使元素返回到初始化前的状态。<br>**语法**<br>```javascript<br>$(".selector").draggable("destroy");<br>``` |
| 2 | **`disable()`** <br> 禁用拖动功能。在下次调用`draggable("enable")`方法之前，元素无法移动。<br>**语法**<br>```javascript<br>$(".selector").draggable("disable");<br>``` |
| 3 | **`enable()`** <br> 重新激活拖动管理。元素可以再次移动。<br>**语法**<br>```javascript<br>$(".selector").draggable("enable");<br>``` |
| 4 | **`option(optionName)`** <br> 获取当前与指定`optionName`关联的值。其中`optionName`是要获取的选项名称，类型为`String`。<br>**语法**<br>```javascript<br>var isDisabled = $( ".selector" ).draggable( "option", "disabled" );<br>``` |
| 5 | **`option()`** <br> 获取一个包含键/值对的对象，表示当前的可拖动选项哈希。<br>**语法**<br>```javascript<br>var options = $( ".selector" ).draggable( "option" );<br>``` |
| 6 | **`option(optionName, value)`** <br> 设置与指定`optionName`关联的可拖动选项的`value`。其中`optionName`是要设置的选项名称，`value`是要为该选项设置的值。<br>**语法**<br>```javascript<br>$( ".selector" ).draggable( "option", "disabled", true );<br>``` |
| 7 | **`option(options)`** <br> 为可拖动设置一个或多个选项。其中`options`是要设置的选项-值对的映射。<br>**语法**<br>```javascript<br>$(".selector").draggable("option", { disabled: true } );<br>``` |
| 8 | **`widget()`** <br> 返回一个包含可拖动元素的jQuery对象。<br>**语法**<br>```javascript<br>var widget = $(".selector" ).draggable("widget");<br>``` |

### 示例

现在让我们看一个使用上表中操作的示例。以下示例演示了操作`disable`和`enable`的使用。

```html
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>
   </head>

   <body>
      <div id = "div7" style = "border:solid 1px;background-color:gainsboro;">
         <span>You can't move me. Dragging is disabled.</span><br><br>
      </div>
      <div id = "div8" style = "border:solid 1px;background-color:grey;">
         <span>You can move me. Dragging is enabled.</span><br><br>
      </div>

      <script>
         $("#div7 span").draggable ();
         $("#div7 span").draggable ('disable');
         $("#div8 span").draggable ();
         $("#div8 span").draggable ('enable');
      </script>
   </body>
</html>
```

让我们将上面的代码保存在HTML文件`dragexample.htm`中，并在支持JavaScript的标准浏览器中打开它，您应该看到以下输出 -

[/jqueryui/src/disable_enable.htm](/jqueryui/src/disable_enable.htm)

正如您所看到的，第一个元素被禁用，第二个元素的拖动被启用，您可以尝试拖动它。

## Event Management on the Moved elements

In addition to the `draggable(options)` method which we saw in the previous sections, jQuery UI provides event methods which gets triggered for a particular event. These event methods are listed below:

| Sr.No. | Event Method & Description |
| :--- | :--- |
| 1 | [`create(event, ui)`](#event_create) Triggered when the draggable is created. Where `event` is of type `Event`, and `ui` is of type `Object`. |
| 2 | [`drag(event, ui)`](#event_drag) Triggered while the mouse is moved during the dragging. Where `event` is of type `Event`, and `ui` is of type `Object` like `helper`, `position`, `offset`. |
| 3 | [`start(event, ui)`](#event_start) Triggered when dragging starts. Where `event` is of type `Event`, and `ui` is of type `Object` like `helper`, `position`, `offset`. |
| 4 | [`stop(event, ui)`](#event_stop) Triggered when dragging stops. Where `event` is of type `Event`, and `ui` is of type `Object` like `helper`, `position`, `offset`. |

### Event - `create(event, ui)`

Triggered when the draggable is created. Where `event` is of type `Event`, and `ui` is of type `Object`.

**Syntax**

```javascript
$(".selector").draggable({
   create: function(event, ui) {}
});
```

### Event - `drag(event, ui)`

Triggered while the mouse is moved during the dragging. Where `event` is of type `Event`, and `ui` is of type `Object` like `helper`, `position`, `offset`.

**Syntax**

```javascript
$(".selector").draggable({
   drag: function(event, ui) {}
});
```

### Event - `start(event, ui)`

Triggered when dragging starts. Where `event` is of type `Event`, and `ui` is of type `Object` like `helper`, `position`, `offset`.

**Syntax**

```javascript
$(".selector").draggable({
   start: function(event, ui) {}
});
```

### Event - `stop(event, ui)`

Triggered when dragging stops. Where `event` is of type `Event`, and `ui` is of type `Object` like `helper`, `position`, `offset`.

**Syntax**

```javascript
$(".selector").draggable({
   stop: function(event, ui) {}
});
```

### Example

以下示例演示了在拖动功能期间使用事件方法。此示例演示了 `drag` 事件的使用。

```html
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>
   </head>

   <body>
      <div id = "div9" style = "border:solid 1px;background-color:gainsboro;">
         <span>Drag me to check the event method firing</span><br /><br />
      </div>

      <script>
         $("#div9 span").draggable ({
            cursor: "move",
            axis : "x",
            drag: function( event, ui ) {
               alert("hi..");
            }
         });
      </script>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `Dragexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它，您应该得到以下输出：

[/jqueryui/src/drag_event.htm](/jqueryui/src/drag_event.htm)

现在尝试拖动写入的内容，您将看到拖动事件的开始被触发，这会导致显示一个对话框，并且光标将更改为移动图标，并且文本将仅在 X 轴上移动。