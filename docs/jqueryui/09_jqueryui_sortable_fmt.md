# jQueryUI - 可排序

jQueryUI 提供 `sortable()` 方法来使用鼠标对列表或网格中的元素重新排序。此方法根据作为第一个参数传递的操作字符串执行可排序操作。

## 句法

`sortable()` 方法可以以两种形式使用：

*   `$(selector, context).sortable(options)` 方法
*   `$(selector, context).sortable("action", [params])` 方法

### `$(selector, context).sortable(options)` 方法

`sortable(options)` 方法声明 HTML 元素包含可互换的元素。`options` 参数是一个对象，指定重新排序期间涉及的元素的 Behave。

#### 句法

```
$(selector, context).sortable(options);
```

下表列出了可以与此方法一起使用的不同选项：

| 序号 | 选项和说明 |
| :--- | :--- |
| 1 | **[appendTo](#option_appendTo)**<br>此选项指定在移动/拖动期间将插入使用 `options.helper` 创建的新元素的元素。默认情况下它的值为 `parent`。<br><br>This option specifies the element in which the new element created with `options.helper` will be inserted during the time of the move/drag. By default its value is `parent`.<br><br>This can be of type −<br>*   **Selector** − This indicates a selector specifying which element to append the helper to..<br>*   **jQuery** − This indicates a jQuery object containing the element to append the helper to.<br>*   **Element** − An element in the Document Object Model (DOM) to append the helper to.<br>*   **String** − The string "parent" will cause the helper to be a sibling of the sortable item.<br>**Syntax**<br>```<br>$(".selector").sortable(<br>   { appendTo: document.body }<br>);<br>``` |
| 2 | **[axis](#option_axis)**<br>该选项指示移动轴（“x”是水平的，“y”是垂直的）。默认情况下它的值为 `false`。<br><br>**Option - axis**<br>This option indicates an axis of movement ("x" is horizontal, "y" is vertical). By default its value is `false`.<br>**Syntax**<br>```<br>$(".selector").sortable(<br>   { axis: "x" }<br>);<br>``` |
| 3 | **[cancel](#option_cancel)**<br>此选项用于防止通过单击任何选择器元素对元素进行排序。默认情况下，其值为 `"input,textarea,button,select,option"`。<br><br>**Option - cancel**<br>This option is used to prevent sorting of elements by clicking on any of the selector elements. By default its value is `"input,textarea,button,select,option"`.<br>**Syntax**<br>```<br>$(".selector").sortable(<br>   { cancel: "a,button" }<br>);<br>``` |
| 4 | **[connectWith](#option_connectWith)**<br>此选项是一个选择器，用于标识另一个可以接受此可排序项的可排序元素。这允许将一个列表中的项目移动到其他列表，这是一种频繁且有用的用户交互。如果省略，则不连接其他元件。这是一种单向关系。默认情况下它的值为 `false`。<br><br>**Option - connectWith**<br>This option is a Selector that identifies another sortable element that can accept items from this sortable. This allows items from one list to be moved to other lists, a frequent and useful user interaction. If omitted, no other element is connected. This is a one-way relationship. By default its value is `false`.<br>**Syntax**<br>```<br>$(".selector").sortable(<br>   { connectWith: "#identifier" }<br>);<br>``` |
| 5 | **[containment](#option_containment)**<br>该选项指示发生位移的元素。该元素将由选择器（仅考虑列表中的第一项）、DOM 元素或字符串“parent”（父元素）或“window”（HTML 页面）表示。<br><br>**Option - containment**<br>This option indicates an element within which the displacement takes place.<br><br>This can be of type −<br>*   **Selector** − This indicates a selector. The element will be represented by a selector (only the first item in the list will be considered)<br>*   **Element** − An DOM element to use as the container.<br>*   **String** − The string identifying an element to use as the container. Possible values are `parent` (parent element), `document` or `window` (HTML page).<br>**Syntax**<br>```<br>$(".selector").sortable(<br>   { containment: "parent" }<br>);<br>``` |
| 6 | **[cursor](#option_cursor)**<br>指定元素移动时光标的 CSS 属性。它代表鼠标指针的形状。默认情况下，其值为 `"auto"`。<br><br>**Option - cursor**<br>Specifies the cursor CSS property when the element moves. It represents the shape of the mouse pointer. By default its value is `"auto"`. Possible values are −<br>*   `"crosshair"` (across)<br>*   `"default"` (an arrow)<br>*   `"pointer"` (hand)<br>*   `"move"` (two arrows cross)<br>*   `"e-resize"` (expand to the right)<br>*   `"ne-resize"` (expand up right)<br>*   `"nw-resize"` (expand up left)<br>*   `"n-resize"` (expand up)<br>*   `"se-resize"` (expand down right)<br>*   `"sw-resize"` (expand down left)<br>*   `"s-resize"` (expand down)<br>*   `"auto"` (default)<br>*   `"w-resize"` (expand left)<br>*   `"text"` (pointer to write text)<br>*   `"wait"` (hourglass)<br>*   `"help"` (help pointer)<br>**Syntax**<br>```<br>$(".selector").sortable(<br>   { cursor: "move" }<br>);<br>``` |
| 7 | **[cursorAt](#option_cursorAt)**<br>设置拖动助手相对于鼠标光标的偏移。坐标可以使用一个或两个键的组合以散列形式给出：{top, left, right, bottom}。默认情况下其值为 `false`。<br><br>**Option - cursorAt**<br>Sets the offset of the dragging helper relative to the mouse cursor. Coordinates can be given as a hash using a combination of one or two keys: { top, left, right, bottom }. By default its value is `false`.<br>**Syntax**<br>```<br>$(".selector").sortable(<br>   { cursorAt: { left: 5 } }<br>);<br>``` |
| 8 | **[delay](#option_delay)**<br>延迟（以毫秒为单位），之后考虑鼠标的第一次移动。位移可能会在该时间之后开始。默认情况下其值为 `0`。<br><br>**Option - delay** |

Delay, in milliseconds, after which the first movement of the mouse is taken into account. The displacement may begin after that time. By default its value is `"0"`.

## Syntax

```javascript
$(".selector").sortable(
   { delay: 150 }
);
```

## Option - disabled

This option if set to `true`, disables the sortable functionality. By default its value is `false`.

### Syntax

```javascript
$(".selector").sortable(
   { disabled: true }
);
```

## Option - distance

Number of pixels that the mouse must be moved before the sorting starts. If specified, sorting will not start until after mouse is dragged beyond distance. By default its value is `"1"`.

### Syntax

```javascript
$(".selector").sortable(
   { distance: 5 }
);
```

## Option - dropOnEmpty

This option if set to `false`, then items from this sortable can't be dropped on an empty connect sortable. By default its value is `true`.

### Syntax

```javascript
$(".selector").sortable(
   { dropOnEmpty: false }
);
```

## Option - forceHelperSize

If this option if set to `true` forces the helper to have a size. By default its value is `false`.

### Syntax

```javascript
$(".selector").sortable(
   { forceHelperSize: true }
);
```

## Option - forcePlaceholderSize

This option when set to `true`, takes into account the size of the placeholder when an item is moved. This option is only useful if `options.placeholder` is initialized. By default its value is `false`.

### Syntax

```javascript
$(".selector").sortable(
   { forcePlaceholderSize: true }
);
```

## Option - grid

This option is an Array `[x, y]` indicating the number of pixels that the sorting element moves horizontally and vertically during displacement of the mouse. By default its value is `false`.

### Syntax

```javascript
$(".selector").sortable(
   { grid: [ 20, 10 ] }
);
```

## Option - handle

If specified, restricts sort from starting unless the mousedown occurs on the specified element(s). By default its value is `false`.

### Syntax

```javascript
$(".selector").sortable(
   { handle: ".handle" }
);
```

## Option - helper

Allows for a helper element to be used for dragging display. By default its value is `original`. Possible values are −

*   **String** − If set to `"clone"`, then the element will be cloned and the clone will be dragged.
*   **Function** − A function that will return a DOMElement to use while dragging.

### Syntax

```javascript
$(".selector").sortable(
   { helper: "clone" }
);
```

## Option - items

This option specifies which items inside the DOM element to be sorted. By default its value is `"> *"`.

### Syntax

```javascript
$(".selector").sortable(
   { items: "> li" }
);
```

## Option - opacity

This option is used to define the opacity of the helper while sorting. By default its value is `false`.

### Syntax

```javascript
$(".selector").sortable(
   { opacity: 0.5 }
);
```

## Option - placeholder

### Syntax

```javascript
$(".selector").sortable(
   { addClasses: false }
);
```

## Option - revert

This option decides whether the sortable items should revert to their new positions using a smooth animation. By default its value is `false`.

### Syntax

```javascript
$(".selector").sortable(
   { revert: true }
);
```

## Option - scroll

This option is used to enable scrolling. If set to `true` the page scrolls when coming to an edge. By default its value is `true`.

### Syntax

```javascript
$(".selector").sortable(
   { scroll: false }
);
```

## Option - scrollSensitivity

This option indicates how many pixels the mouse must exit the visible area to cause scrolling. By default its value is `20`. This option is used only with `options.scroll` set to `true`.

### Syntax

```javascript
$(".selector").sortable(
   { scrollSensitivity: 10 }
);
```

## Option - scrollSpeed

This option indicates the scrolling speed of the display once the scrolling begins. By default its value is `20`.

### Syntax

```javascript
$(".selector").sortable(
   { scrollSpeed: 40 }
);
```

## Option - tolerance

This option is a `String` that specifies which mode to use for testing whether the item being moved is hovering over another item. By default its value is `"intersect"`. Possible values are −

*   **intersect** − The item overlaps the other item by at least 50%.
*   **pointer** − The mouse pointer overlaps the other item.

### Syntax

```javascript
$(".selector").sortable(
   { tolerance: "pointer" }
);
```

## Option - zIndex

This option represents Z-index for element/helper while being sorted. By default its value is `1000`.

### Syntax

```javascript
$(".selector").sortable(
   { zIndex: 9999 }
);
```

以下部分将向您展示拖动功能的一些工作示例。

### 默认功能

以下示例演示了可排序功能的简单示例，未向`sortable()`方法传递任何参数。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>jQuery UI Sortable - Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         #sortable-1 { list-style-type: none; margin: 0; 
            padding: 0; width: 25%; }
         #sortable-1 li { margin: 0 3px 3px 3px; padding: 0.4em; 
            padding-left: 1.5em; font-size: 17px; height: 16px; }
         .default {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
         }
      </style>

      <script>
         $(function() {
            $( "#sortable-1" ).sortable();
         });
      </script>
   </head>

   <body>
      <ul id = "sortable-1">
         <li class = "default">Product 1</li>
         <li class = "default">Product 2</li>
         <li class = "default">Product 3</li>
         <li class = "default">Product 4</li>
         <li class = "default">Product 5</li>
         <li class = "default">Product 6</li>
         <li class = "default">Product 7</li>
      </ul>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`sortexample.htm`中，并在支持 JavaScript 的标准浏览器中打开它，您应该看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/sortable.htm](/jqueryui/src/sortable.htm)

重新排列上面的产品，用鼠标拖动项目。

### 使用延迟和距离选项

下面的示例演示了JqueryUI 的排序功能中三个选项**(a) 延迟**和**(b) 距离**的用法。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>jQuery UI Sortable - Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         #sortable-2, #sortable-3 { list-style-type: none; margin: 0; 
            padding: 0; width: 25%; }
         #sortable-2 li, #sortable-3 li { margin: 0 3px 3px 3px; padding: 0.4em; 
            padding-left: 1.5em; font-size: 17px; height: 16px; }
         .default {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
         }
      </style>

      <script>
         $(function() {
            $( "#sortable-2" ).sortable({
               delay:500
            });
            $( "#sortable-3" ).sortable({
               distance:30
            });
         });
      </script>
   </head>

   <body>
      <h3>Delay by 500ms</h3>
      <ul id = "sortable-2">
         <li class = "default">Product 1</li>
         <li class = "default">Product 2</li>
         <li class = "default">Product 3</li>
         <li class = "default">Product 4</li>
      </ul>
      <h3>Distance Delay by 30px</h3>
      <ul id = "sortable-3">
         <li class = "default">Product 1</li>
         <li class = "default">Product 2</li>
         <li class = "default">Product 3</li>
         <li class = "default">Product 4</li>
      </ul>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`sortexample.htm`中，并在支持 JavaScript 的标准浏览器中打开它，您应该看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/delay_distance_sort.htm](/jqueryui/src/delay_distance_sort.htm)

重新排列上面的产品，用鼠标拖动项目。为了防止按延迟（时间）或距离进行意外排序，我们设置了在使用延迟选项开始排序之前需要拖动元素的毫秒数。我们还设置了一个以像素为单位的距离，在使用距离选项开始排序之前需要拖动元素。

### 占位符的使用

下面的例子演示了JqueryUI排序函数中三个选项**占位符**的用法。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>jQuery UI Sortable - Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         #sortable-4 { list-style-type: none; margin: 0; 
            padding: 0; width: 25%; }
         #sortable-4 li { margin: 0 3px 3px 3px; padding: 0.4em; 
            padding-left: 1.5em; font-size: 17px; height: 16px; }
         .highlight {
            border: 1px solid red;
            font-weight: bold;
            font-size: 45px;
            background-color: #333333;
         }
         .default {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
         }
      </style>

      <script>
         $(function() {
            $( "#sortable-4" ).sortable({
               placeholder: "highlight"
            });
         });
      </script>
   </head>

   <body>
      <ul id = "sortable-4">
         <li class = "default">Product 1</li>
         <li class = "default">Product 2</li>
         <li class = "default">Product 3</li>
         <li class = "default">Product 4</li>
         <li class = "default">Product 5</li>
         <li class = "default">Product 6</li>
         <li class = "default">Product 7</li>
      </ul>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`sortexample.htm`中，并在支持 JavaScript 的标准浏览器中打开它，您应该看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/placeholder.htm](/jqueryui/src/placeholder.htm)

尝试拖动项目来重新排列它们，当您拖动项目时，占位符（我们使用`highlight`类来设置此空间的样式）将显示在可用位置。

### 使用 Connectwith 和 Droponempty 选项

下面的示例演示了JqueryUI 的排序函数中三个选项**(a) connectWith**和**(b) dropOnEmpty**的用法。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>jQuery UI Sortable - Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         #sortable-5, #sortable-6,#sortable-7 { 
            list-style-type: none; margin: 0; padding: 0;
            width: 20%;float:left }
         #sortable-5 li, #sortable-6 li,#sortable-7 li { 
            margin: 0 3px 3px 3px; padding: 0.4em; 
            padding-left: 1.5em; font-size: 17px; height: 16px; }
         .default {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
         }
      </style>

      <script>
         $(function() {
            $( "#sortable-5, #sortable-6" ).sortable({
               connectWith: "#sortable-5, #sortable-6"
            });
            $( "#sortable-7").sortable({
               connectWith: "#sortable-5",
               dropOnEmpty: false
            });
         });
      </script>
   </head>

   <body>
      <ul id = "sortable-5"><h3>List 1</h3>
         <li class = "default">A</li>
         <li class = "default">B</li>
         <li class = "default">C</li>
         <li class = "default">D</li>
      </ul>
      <ul id = "sortable-6"><h3>List 2</h3>
         <li class = "default">a</li>
         <li class = "default">b</li>
         <li class = "default">c</li>
         <li class = "default">d</li>
      </ul>
      <ul id = "sortable-7"><h3>List 3</h3>
         <li class = "default">e</li>
         <li class = "default">f</li>
         <li class = "default">g</li>
         <li class = "default">h</li>
      </ul>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`sortexample.htm`中，并在支持 JavaScript 的标准浏览器中打开它，您应该看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/connectwith_droponempty.htm](/jqueryui/src/connectwith_droponempty.htm)

通过将选择器传递到`connectWith`选项，将一个 List1 中的项目排序到另一个 (List2) 中，反之亦然。这是通过使用 CSS 类对所有相关列表进行分组，然后将该类传递到可排序函数（即 `connectWith: '#sortable-5, #sortable-6'`）来完成的。

尝试将列表 3 下的项目拖到列表 2 或列表 1 中。由于我们已将`dropOnEmpty`选项设置为`false`，因此无法删除这些项目。

## $(selector, context).sortable("action", [params]) 方法

`sortable (action, params)`方法可以对可排序元素执行操作，例如防止位移。该操作在第一个参数中指定为字符串，并且可以根据给定的操作提供一个或多个参数（可选）。

> 基本上，这里的操作什么都不是，只是我们可以以字符串形式使用的 jQuery 方法。

### 句法

```
$(selector, context).sortable("action", [params]);
```

下表列出了此方法的操作：

| 序号 | 动作与描述 |
| :--- | :--- |
| 1 | **[cancel()](#action_cancel)**<br>此操作取消当前的排序操作。这在排序接收和排序停止事件的处理程序中最有用。此方法不接受任何参数。<br>**Action - cancel()**<br>Cancels the current sort operation. This is most useful within handlers for the sort receive and sort stop events. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").sortable("cancel");``` |
| 2 | **[destroy()](#action_destroy)**<br>此操作完全删除了可排序功能。这将使元素返回到其预初始化状态。此方法不接受任何参数。<br>**Action - destroy()**<br>This action removes the sortability functionality completely. This will return the element back to its pre-init state. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").sortable("destroy");``` |
| 3 | **[disable()](#action_disable)**<br>此操作禁用包装集中任何可排序元素的可排序性。元素的可排序性不会被删除，可以通过调用此方法的启用变体来恢复。此方法不接受任何参数。<br>**Action - disable()**<br>This action disables the sortability of any sortable elements in the wrapped set. The sortability of the elements isn’t removed and can be restored by calling the enable variant of this method. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").sortable("disable");``` |
| 4 | **[enable()](#action_enable)**<br>重新启用包装集中已禁用可排序性的任何可排序元素的可排序性。请注意，此方法不会为任何不可排序的元素添加可排序性。此方法不接受任何参数。<br>**Action - enable()**<br>Re-enables sortability on any sortable elements in the wrapped set whose sortability has been disabled. Note that this method won’t add sortability to any non-sortable elements. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").sortable("enable");``` |
| 5 | **[option(optionName)](#action_optionName)**<br>此操作获取当前与指定 `optionName` 关联的值。其中 `optionName` 是要获取的选项的名称。<br>**Action - option( optionName )**<br>This action gets the value currently associated with the specified `optionName`. Where `optionName` is the name of the option to get.<br>**Syntax**<br>```var isDisabled = $(".selector").sortable("option", "disabled");``` |
| 6 | **[option()](#action_option)**<br>获取一个对象，其中包含表示当前可排序选项散列的键/值对。此方法不接受任何参数。<br>**Action - option()**<br>Gets an object containing key/value pairs representing the current sortable options hash. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").sortable("option");``` |
| 7 | **[option(optionName, value)](#action_optionName_value)**<br>此操作设置与指定 `optionName` 关联的可排序选项的值。其中 `optionName` 是要设置的选项的名称，`value` 是要为该选项设置的值。<br>**Action - option( optionName, value )**<br>This action sets the value of the sortable option associated with the specified `optionName`. Where `optionName` is the name of the option to set and `value` is the value to set for the option.<br>**Syntax**<br>```$(".selector").sortable("option", "disabled", true);``` |
| 8 | **[option(options)](#action_options)**<br>为可排序设置一个或多个选项。其中 `options` 是要设置的选项值对的映射。<br>**Action - option( options )**<br>Sets one or more options for the sortable. Where `options` is a map of option-value pairs to set.<br>**Syntax**<br>```$(".selector").sortable("option", { disabled: true });``` |
| 9 | **[refresh()](#action_refresh)**<br>如有必要，此操作会刷新项目列表。此方法不接受任何参数。调用此方法将导致添加到可排序的新项目被识别。<br>**Action - refresh()**<br>This action refreshes the list of items if necessary. This method does not accept any arguments. Calling this method will cause new items added to the sortable to be recognized.<br>**Syntax**<br>```$(".selector").sortable("refresh");``` |
| 10 | **[toArray(options)](#action_toArray)**<br>此方法返回按排序顺序排列的可排序元素的 `id` 值的数组。该方法以 `Options` 为参数，用于自定义序列化或排序顺序。<br>**Action - toArray( options )**<br>This method returns an array of the `id` values of the sortable elements in sorted order. This method takes `Options` as parameter, to customize the serialization or sorted order.<br>**Syntax**<br>```var sortedIDs = $(".selector").sortable("toArray");``` |
| 11 | **[serialize(options)](#action_serialize)**<br>此方法返回由可排序形成的序列化查询字符串（可通过 Ajax 提交）。<br>**Action - serialize( options )**<br>This method returns a serialized query string (submittable via Ajax) formed from the sortable. It works by default by looking at the id of each item in the format "setname_number", and it spits out a hash like "setname[]=number&setname[]=number".<br>**Syntax**<br>```var sorted = $(".selector").sortable("serialize", { key: "sort" });``` |
| 12 | **[refreshPositions()](#action_refreshPositions)**<br>该方法主要在内部用于刷新可排序的缓存信息。此方法不接受任何参数。<br>**Action - refreshPositions()**<br>This method is used mostly internally to refresh the cached information of the sortable. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").sortable("refreshPositions");``` |
| 13 | **[widget()](#action_widget)**<br>此方法返回一个包含可排序元素的 jQuery 对象。此方法不接受任何参数。<br>**Action - widget()**<br>This method returns a jQuery object containing the sortable element. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").sortable("widget");``` |

### 例子

现在让我们看一个使用上表中的操作的示例。以下示例演示了 `toArray(options)` 方法的使用。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>jQuery UI Sortable - Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src="https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         #sortable-8{ list-style-type: none; margin: 0; 
            padding: 0; width: 25%; float:left;}
         #sortable-8 li{ margin: 0 3px 3px 3px; padding: 0.4em; 
            padding-left: 1.5em; font-size: 17px; height: 16px; }
         .default {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
         }
      </style>

      <script>
         $(function() {
            $('#sortable-8').sortable({
               update: function(event, ui) {
                  var productOrder = $(this).sortable('toArray').toString();
                  $("#sortable-9").text (productOrder);
               }
            });
         });
      </script>
   </head>

   <body>
      <ul id = "sortable-8">
         <li id = "1" class = "default">Product 1</li>
         <li id = "2" class = "default">Product 2</li>
         <li id = "3" class = "default">Product 3</li>
         <li id = "4" class = "default">Product 4</li>
      </ul>
      <br>
      <h3><span id = "sortable-9"></span></h3>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `sortexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它，您应该看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/toarray.htm](/jqueryui/src/toarray.htm)

尝试对项目进行排序，项目的顺序显示在底部。这里我们调用 `$(this).sortable('toArray').toString()`，它将给出所有项目 id 的字符串列表，它可能看起来像 `1,2,3,4`。

## 可排序元素的事件管理

除了我们在前面几节中看到的可排序（选项）方法之外，JqueryUI 还提供了针对特定事件触发的事件方法。下面列出了这些事件方法：

### Event - activate(event, ui)

当在连接的可排序对象上开始排序操作时，会在可排序对象上触发此事件。其中 `event` 是 `Event` 类型，`ui` 是 `Object` 类型。`ui` 的可能值如下：

*   `helper` - 一个 jQuery 对象，代表正在被排序的助手元素。
*   `item` - 一个 jQuery 对象，代表当前被拖拽的元素。
*   `offset` - 助手元素的当前绝对位置，表示为 `{ top, left }`。
*   `position` - 助手元素的当前 CSS 位置，表示为 `{ top, left }` 对象。
*   `originalPosition` - 元素的原始位置，表示为 `{ top, left }`。
*   `sender` - 如果元素从一个可排序移动到另一个，则代表来源的可排序对象。
*   `placeholder` - 一个 jQuery 对象，代表被用作占位符的元素。

**语法**

```javascript
$( ".selector" ).sortable({
   activate: function( event, ui ) {}
});
```

### Event - beforeStop(event, ui)

当排序操作即将结束且辅助元素和占位符元素引用仍然有效时，会触发此事件。其中 `event` 是 `Event` 类型，`ui` 是 `Object` 类型。`ui` 的可能值如下：

*   `helper` - 一个 jQuery 对象，代表正在被排序的助手元素。
*   `item` - 一个 jQuery 对象，代表当前被拖拽的元素。
*   `offset` - 助手元素的当前绝对位置，表示为 `{ top, left }`。
*   `position` - 助手元素的当前 CSS 位置，表示为 `{ top, left }` 对象。
*   `originalPosition` - 元素的原始位置，表示为 `{ top, left }`。
*   `sender` - 如果元素从一个可排序移动到另一个，则代表来源的可排序对象。
*   `placeholder` - 一个 jQuery 对象，代表被用作占位符的元素。

**语法**

```javascript
$( ".selector" ).sortable({
   beforeStop: function( event, ui ) {}
});
```

### Event - change(event, ui)

当排序元素在 DOM 中更改位置时会触发此事件。其中 `event` 是 `Event` 类型，`ui` 是 `Object` 类型。`ui` 的可能值如下：

*   `helper` - 一个 jQuery 对象，代表正在被排序的助手元素。
*   `item` - 一个 jQuery 对象，代表当前被拖拽的元素。
*   `offset` - 助手元素的当前绝对位置，表示为 `{ top, left }`。
*   `position` - 助手元素的当前 CSS 位置，表示为 `{ top, left }` 对象。
*   `originalPosition` - 元素的原始位置，表示为 `{ top, left }`。
*   `sender` - 如果元素从一个可排序移动到另一个，则代表来源的可排序对象。
*   `placeholder` - 一个 jQuery 对象，代表被用作占位符的元素。

**语法**

```javascript
$( ".selector" ).sortable({
   change: function( event, ui ) {}
});
```

### Event - create(event, ui)

创建可排序时会触发此事件。其中 `event` 是 `Event` 类型，`ui` 是 `Object` 类型。`ui` 对象是空的，但为了与其他事件保持一致而包含在内。

**语法**

```javascript
$( ".selector" ).sortable({
   create: function( event, ui ) {}
});
```

### Event - deactivate(event, ui)

当连接的排序停止时触发此事件，并传播到连接的可排序。其中 `event` 是 `Event` 类型，`ui` 是 `Object` 类型。`ui` 的可能值如下：

*   `helper` - 一个 jQuery 对象，代表正在被排序的助手元素。
*   `item` - 一个 jQuery 对象，代表当前被拖拽的元素。
*   `offset` - 助手元素的当前绝对位置，表示为 `{ top, left }`。
*   `position` - 助手元素的当前 CSS 位置，表示为 `{ top, left }` 对象。

## Event - deactivate(event, ui)

当排序项停用时触发此事件。

Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `originalPosition` − The original position of the element represented as `{ top, left }`.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

### Syntax

```javascript
$( ".selector" ).sortable({
   deactivate: function( event, ui ) {}
});
```

## Event - out(event, ui)

当排序项移离连接列表时会触发此事件。

Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as `{ top, left }`.
*   `position` − Current CSS position of the helper as `{ top, left }` object.
*   `originalPosition` − The original position of the element represented as `{ top, left }`.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

### Syntax

```javascript
$( ".selector" ).sortable({
   out: function( event, ui ) {}
});
```

## Event - over(event, ui)

当排序项移入连接列表时会触发此事件。

Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as `{ top, left }`.
*   `position` − Current CSS position of the helper as `{ top, left }` object.
*   `originalPosition` − The original position of the element represented as `{ top, left }`.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

### Syntax

```javascript
$( ".selector" ).sortable({
   over: function( event, ui ) {}
});
```

## Event - receive(event, ui)

当连接的列表收到来自另一个列表的排序项时，会触发此事件。

Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as `{ top, left }`.
*   `position` − Current CSS position of the helper as `{ top, left }` object.
*   `originalPosition` − The original position of the element represented as `{ top, left }`.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

### Syntax

```javascript
$( ".selector" ).sortable({
   receive: function( event, ui ) {}
});
```

## Event - remove(event, ui)

当排序项从连接的列表中删除并拖到另一个列表中时，会触发此事件。

Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as `{ top, left }`.
*   `position` − Current CSS position of the helper as `{ top, left }` object.
*   `originalPosition` − The original position of the element represented as `{ top, left }`.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.

### Event - sort(event, ui)

This event is repeatedly triggered for mousemove events during a sort operation. Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as { top, left }..
*   `position` − Current CSS position of the helper as { top, left } object.
*   `originalPosition` − The original position of the element represented as { top, left }.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

**Syntax**

```
$( ".selector" ).sortable({
   sort: function( event, ui ) {}
});
```

### Event - start(event, ui)

This event is triggered when a sort operation starts. Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as { top, left }..
*   `position` − Current CSS position of the helper as { top, left } object.
*   `originalPosition` − The original position of the element represented as { top, left }.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

**Syntax**

```
$( ".selector" ).sortable({
   start: function( event, ui ) {}
});
```

### Event - stop(event, ui)

This event is triggered when a sort operation has concluded. Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as { top, left }..
*   `position` − Current CSS position of the helper as { top, left } object.
*   `originalPosition` − The original position of the element represented as { top, left }.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

**Syntax**

```
$( ".selector" ).sortable({
   stop: function( event, ui ) {}
});
```

### Event - update(event, ui)

This event is triggered when a sort operation stops and the position of the item has been changed. Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `helper` − A jQuery object representing the helper being sorted.
*   `item` − A jQuery object representing the current dragged element.
*   `offset` − The current absolute position of the helper represented as { top, left }..
*   `position` − Current CSS position of the helper as { top, left } object.
*   `originalPosition` − The original position of the element represented as { top, left }.
*   `sender` − The sortable that the item comes from if moving from one sortable to another.
*   `placeholder` − The jQuery object representing the element being used as a placeholder.

**Syntax**

```
$( ".selector" ).sortable({
   update: function( event, ui ) {}
});
```

### 例子

以下示例演示了放置功能期间事件方法的用法。此示例演示了`事件接收`、`启动`和`停止`的使用。

```
<!DOCTYPE html>
<html>
   <head>
      <title>jQuery UI Sortable - Example</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         #sortable-10, #sortable-11 { list-sty
```