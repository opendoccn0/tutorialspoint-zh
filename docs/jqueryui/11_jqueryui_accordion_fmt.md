# jQueryUI - 手风琴

***

jQueryUI 中的 Accordion Widget 是一个基于 jQuery 的可扩展和可折叠内容容器，它被分成多个部分，可能看起来像选项卡。jQueryUI 提供了 `Accordion()` 方法来实现这一点。

## 句法

`Accordion()` 方法可以以两种形式使用：

*   `$(selector, context).accordion(options)` 方法
*   `$(selector, context).accordion("action", params)` 方法

## `$(selector, context).accordion(options)` 方法

`Accordion(options)` 方法声明 HTML 元素及其内容应作为手风琴菜单进行处理和管理。`options` 参数是一个指定所涉及菜单的外观和行为的对象。

### 句法

```
$(selector, context).accordion (options);
```

您可以使用 Javascript 对象一次提供一个或多个选项。如果要提供多个选项，那么您将使用逗号分隔它们，如下所示：

```
$(selector, context).accordion({option1: value1, option2: value2..... });
```

下表列出了可以与此方法一起使用的不同选项：

| 序号 | 选项和说明 |
| :--- | :--- |
| 1 | **active**<br>表示第一次访问该页面时打开的菜单的索引。默认情况下它的值为 `0`，即第一个菜单。<br><br>这可以是类型：<br>*   **Boolean** − 如果设置为 `false` 将折叠所有面板。这需要 `collapsible` 选项为 `true`。<br>*   **Integer** − 活动（打开）面板的基于零的索引。负值从最后一个面板开始向后选择面板。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { active: 2 }<br>);<br>``` |
| 2 | **animate**<br>此选项用于设置如何以动画方式更改面板。默认情况下，其值为 `{}`。<br><br>这可以是类型：<br>*   **Boolean** − 值为 `false` 将禁用动画。<br>*   **Number** − 以毫秒为单位的持续时间。<br>*   **String** − 与默认持续时间一起使用的缓动效果名称。<br>*   **Object** − 包含 `easing` 和 `duration` 属性的动画设置对象。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { animate: "bounceslide" }<br>);<br>``` |
| 3 | **collapsible**<br>当此选项设置为 `true` 时，它允许用户通过单击菜单来关闭菜单。默认情况下，单击打开面板的标题没有任何效果。默认情况下它的值为 `false`。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { collapsible: true }<br>);<br>``` |
| 4 | **disabled**<br>当此选项设置为 `true` 时，将禁用手风琴。默认情况下它的值为 `false`。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { disabled: true }<br>);<br>``` |
| 5 | **event**<br>此选项指定用于选择折叠式标题的事件。默认情况下，其值为 `click`。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { event: "mouseover" }<br>);<br>``` |
| 6 | **header**<br>此选项指定一个选择器或元素来覆盖用于标识标题元素的默认模式。默认情况下，其值为 `> li > :first-child,> :not(li):even`。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { header: "h3" }<br>);<br>``` |
| 7 | **heightStyle**<br>此选项用于控制折叠面板和面板的高度。默认情况下，其值为 `auto`。<br><br>可能的值有：<br>*   **auto** − 所有面板将设置为最高面板的高度。<br>*   **fill** − 根据手风琴父元素的高度扩展到可用高度。<br>*   **content** − 每个面板将仅与其内容一样高。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { heightStyle: "fill" }<br>);<br>``` |
| 8 | **icons**<br>此选项是一个对象，它定义要在打开和关闭的面板的标题文本左侧使用的图标。用于关闭面板的图标指定为名为 `header` 的属性，而用于打开面板的图标指定为名为 `activeHeader` 的属性。默认情况下，其值为 `{ "header": "ui-icon-triangle-1-e", "activeHeader": "ui-icon-triangle-1-s" }`。<br>**语法**<br>```<br>$( ".selector" ).accordion(<br>   { icons: { "header": "ui-icon-plus", "activeHeader": "ui-icon-minus" } }<br>);<br>``` |

以下部分将向您展示手风琴小部件功能的一些工作示例。

### 默认功能

以下示例演示了 Accordion 小部件功能的简单示例，不向 `Accordion()` 方法传递任何参数。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Accordion Example </title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $( "#accordion-1" ).accordion();
         });
      </script>

      <style>
         #accordion-1{font-size: 14px;}
      </style>
   </head>

   <body>
      <div id = "accordion-1">
         <h3>Tab 1</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. 
               Ut enim ad minim veniam, quis nostrud exercitation ullamco 
               laboris nisi ut aliquip ex ea commodo consequat. 
            </p>
         </div>
         <h3>Tab 2</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. 
               Ut enim ad minim veniam, quis nostrud exercitation ullamco 
               laboris nisi ut aliquip ex ea commodo consequat.     
            </p>
         </div>
         <h3>Tab 3</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. 
               Ut enim ad minim veniam, quis nostrud exercitation ullamco 
               laboris nisi ut aliquip ex ea commodo consequat.     
            </p>
         </div>
      </div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `Accordionexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果：

[/jqueryui/src/accordion_method.htm](/jqueryui/src/accordion_method.htm)

单击标题（选项卡 1、选项卡 2、选项卡 3）可展开/折叠分成逻辑部分的内容，就像选项卡一样。

## 使用折叠式

下面的示例演示了JqueryUI 的折叠小部件中三个`collapsible`选项的用法。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Accordion Example </title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $( "#accordion-2" ).accordion({
               collapsible: true
            });
         });
      </script>

      <style>
         #accordion-2{font-size: 14px;}
      </style>
   </head>

   <body>
      <div id = "accordion-2">
         <h3>Tab 1</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore magna 
               aliqua. Ut enim ad minim veniam, quis nostrud exercitation 
               ullamco laboris nisi ut aliquip ex ea commodo consequat. 
            </p>
         </div>
         <h3>Tab 2</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore magna 
               aliqua. Ut enim ad minim veniam, quis nostrud exercitation 
               ullamco laboris nisi ut aliquip ex ea commodo consequat.      
            </p>
         </div>
         <h3>Tab 3</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore magna 
               aliqua. Ut enim ad minim veniam, quis nostrud exercitation 
               ullamco laboris nisi ut aliquip ex ea commodo consequat.      
            </p>
            <ul>
               <li>List item one</li>
               <li>List item two</li>
               <li>List item three</li>
            </ul>
         </div>
      </div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`Accordionexample.htm`中，并在支持 JavaScript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

`/jqueryui/src/collapsible_method.htm`

这里我们将 `collapsible` 设置为`true`。单击手风琴标题，这可以折叠活动部分。

## heightStyle的使用

下面的示例演示了JqueryUI 的折叠小部件中三个选项`heightStyle`的用法。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Accordion Example </title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $( "#accordion-3" ).accordion({
               heightStyle: "content"
            });
            $( "#accordion-4" ).accordion({
               heightStyle: "fill"
            });
         });
      </script>

      <style>
         #accordion-3, #accordion-4{font-size: 14px;}
      </style>
   </head>

   <body>
      <h3>Height style-content</h3>
      <div style = "height:250px">
         <div id = "accordion-3">
            <h3>Tab 1</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
                  sed do eiusmod tempor incididunt ut labore et dolore 
                  magna aliqua.
               </p>
               <ul>
                  <li>List item one</li>
                  <li>List item two</li>
                  <li>List item three</li>
                  <li>List item four</li>
                  <li>List item five</li>
               </ul>
            </div>
            <h3>Tab 2</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
                  sed do eiusmod tempor incididunt ut labore et dolore 
                  magna aliqua.
               </p>
            </div>
            <h3>Tab 3</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
                  sed do eiusmod tempor incididunt ut labore et dolore 
                  magna aliqua. 
               </p>
            </div>
         </div>
      </div><br><br>

      <h3>Height style-Fill</h3>
      <div style = "height:250px">
         <div id = "accordion-4">
            <h3>Tab 1</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing 
                  elit, sed do eiusmod tempor incididunt ut labore 
                  et dolore magna aliqua.
               </p>
               <ul>
                  <li>List item one</li>
                  <li>List item two</li>
                  <li>List item three</li>
                  <li>List item four</li>
                  <li>List item five</li>
               </ul>
            </div>
            <h3>Tab 2</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing 
                  elit, sed do eiusmod tempor incididunt ut labore 
                  et dolore magna aliqua.
               </p>
            </div>
            <h3>Tab 3</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing 
                  elit, sed do eiusmod tempor incididunt ut labore 
                  et dolore magna aliqua. 
               </p>
            </div>
         </div>
      </div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`Accordionexample.htm`中，并在支持 JavaScript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

`/jqueryui/src/heightstyle.htm`

这里我们有两个手风琴，第一个手风琴的`heightStyle`选项设置为`content`，这允许手风琴面板保持其原始高度。第二个手风琴的`heightStyle`选项设置为`fill`，脚本会自动将手风琴的尺寸设置为其父容器的高度。

### $(selector, context).accordion("action", params) 方法

`$(selector, context).accordion("action", params)`方法可以对 Accordion 元素执行操作，例如选择/取消选择 Accordion 菜单。该操作被指定为第一个参数中的字符串（例如，“disable”禁用所有菜单）。查看下表中可以通过的操作。

### 句法

```
$(selector, context).accordion("action", params);
```

下表列出了可以与此方法一起使用的不同操作：

| 序号 | 动作与描述 |
| :--- | :--- |
| 1 | [`destroy`](#action_destroy) 此操作完全破坏了元素的手风琴功能。元素返回到其初始化前的状态。<br>`Action - destroy`<br>This action destroys the accordion functionality of an element completely. The elements return to their pre-init state.<br>**Syntax**<br>```$(".selector").accordion("destroy");``` |
| 2 | [`disable`](#action_disable) 此操作禁用所有菜单。不会考虑任何点击。此方法不接受任何参数。<br>`Action - disable`<br>This action disable all menus. No click will be taken into account. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").accordion("disable");``` |
| 3 | [`enable`](#action_enable) 此操作将重新激活所有菜单。再次考虑点击次数。此方法不接受任何参数。<br>`Action - enable`<br>This action reactivate all menus. The clicks are again considered. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").accordion("enable");``` |
| 4 | [`option(optionName)`](#action_optionName) 此操作获取当前与指定 `optionName` 关联的折叠元素的值。这需要一个字符串值作为参数。<br>`Action - option( optionName )`<br>This action gets the value of currently associated accordion element with the specified `optionName`. This takes a String value as argument.<br>**Syntax**<br>```var isDisabled = $(".selector").accordion("option", "disabled");``` |
| 5 | [`option()`](#action_option) 此操作获取一个对象，其中包含表示当前折叠选项哈希的键/值对。<br>`Action - option`<br>This action gets an object containing key/value pairs representing the current accordion options hash.<br>**Syntax**<br>```var options = $(".selector").accordion("option");``` |
| 6 | [`option(optionName, value)`](#action_optionName_value) 此操作设置与指定 `optionName` 关联的折叠选项的值。<br>`Action - option( optionName, value )`<br>This action sets the value of the accordion option associated with the specified `optionName`.<br>**Syntax**<br>```$(".selector").accordion("option", "disabled", true);``` |
| 7 | [`option(options)`](#action_options) 此操作为手风琴设置一个或多个选项。<br>`Action - option( options )`<br>This action sets one or more options for the accordion. Where `options` is a map of option-value pairs to set.<br>**Syntax**<br>```$(".selector").accordion("option", { disabled: true });``` |
| 8 | [`refresh()`](#action_refresh) 此操作处理直接在 DOM 中添加或删除的任何标题和面板。然后它重新计算折叠面板的高度。结果取决于内容和 `heightStyle` 选项。此方法不接受任何参数。<br>`Action - refresh`<br>This action processes any headers and panels that were added or removed directly in the DOM. It then recomputes the height of the accordion panels. Results depend on the content and the `heightStyle` option. This method does not accept any arguments.<br>**Syntax**<br>```$(".selector").accordion("refresh");``` |
| 9 | [`widget()`](#action_widget) 此操作返回手风琴小部件元素；用 `ui-accordion` 类名注释的一个。<br>`Action - widget`<br>This action returns the accordion widget element; the one annotated with the `ui-accordion` class name.<br>**Syntax**<br>```var widget = $(".selector").accordion("widget");``` |

### 例子

现在让我们看一个使用上表中的操作的示例。以下示例演示了 `option(optionName, value)` 方法的使用。

```html
<!doctype html>
<html lang="en">
   <head>
      <meta charset="utf-8">
      <title>jQuery UI Accordion Example</title>
      <link href="https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css" rel="stylesheet">
      <script src="https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src="https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $("#accordion-5").accordion({
               disabled: false
            });
            $("input").each(function () {
               $(this).change(function () {
                  if ($(this).attr("id") == "disableaccordion") {
                     $("#accordion-5").accordion("option", "disabled", true);
                  } else {
                     $("#accordion-5").accordion("option", "disabled", false);
                  }
               });
            });
         });
      </script>

      <style>
         #accordion-5{font-size: 14px;}
      </style>
   </head>

   <body>
      <div id="accordion-5">
         <h3>Tab 1</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing elit,
                  sed do eiusmod tempor incididunt ut labore et dolore magna
                  aliqua. Ut enim ad minim veniam, quis nostrud
                  exercitation ullamco laboris nisi ut aliquip ex ea
                  commodo consequat.
               </p>
            </div>
            <h3>Tab 2</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing elit,
                  sed do eiusmod tempor incididunt ut labore et dolore magna
                  aliqua. Ut enim ad minim veniam, quis nostrud
                  exercitation ullamco laboris nisi ut aliquip ex ea
                  commodo consequat.
               </p>
            </div>
            <h3>Tab 3</h3>
            <div>
               <p>
                  Lorem ipsum dolor sit amet, consectetur adipisicing elit,
                  sed do eiusmod tempor incididunt ut labore et dolore magna
                  aliqua. Ut enim ad minim veniam, quis nostrud
                  exercitation ullamco laboris nisi ut aliquip ex ea
                  commodo consequat.
               </p>
               <ul>
                  <li>List item one</li>
                  <li>List item two</li>
                  <li>List item three</li>
               </ul>
            </div>
         </div>
         <div style="margin-top:30px">
            <input type="radio" name="disable" id="disableaccordion"
               value="disable">Disable accordion
            <input type="radio" name="disable" id="enableaccordion" checked
               value="enable">Enable accordion
         </div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `Accordionexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它，您还必须看到以下输出 -

[/jqueryui/src/option_method.htm](/jqueryui/src/option_method.htm)

在这里，我们演示了手风琴的启用和禁用。选择相应的单选按钮来检查每个操作。

## 手风琴元素的事件管理

除了我们在前面几节中看到的折叠（选项）方法之外，JqueryUI 还提供了针对特定事件触发的事件方法。下面列出了这些事件方法：

| 序号 | 活动方式及说明 |
| :--- | :--- |
| 1 | [激活（事件，用户界面）](#event_activate)当菜单被激活时会触发该事件。该事件仅在面板激活时触发，在创建手风琴小部件时不会为初始面板触发该事件。 |
| 2 | [beforeActivate（事件，用户界面）](#event_beforeActivate)该事件在面板激活之前触发。可以取消此事件以防止面板激活。 |
| 3 | [创建（事件，用户界面）](#event_create)创建手风琴时会触发此事件。 |

### Event - activate(event, ui)

This event is triggered when a menu is activated. This event is only fired on panel activation, it is not fired for the initial panel when the accordion widget is created. Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `newHeader` − A jQuery object representing the header that was just activated.
*   `oldHeader` − A jQuery object representing the header that was just deactivated.
*   `newPanel` − A jQuery object representing the panel that was just activated.
*   `oldPanel` − A jQuery object representing the panel that was just deactivated.

**Syntax**

```javascript
$( ".selector" ).accordion({
   activate: function( event, ui ) {}
});
```

### Event - beforeActivate(event, ui)

This event is triggered before a panel is activated. This event can be canceled to prevent the panel from activating. Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `newHeader` − A jQuery object representing the header that is about to be activated.
*   `oldHeader` − A jQuery object representing the header that is about to be deactivated.
*   `newPanel` − A jQuery object representing the panel that is about to be activated.
*   `oldPanel` − A jQuery object representing the panel that is about to be deactivated.

**Syntax**

```javascript
$( ".selector" ).accordion({
   beforeActivate: function( event, ui ) {}
});
```

### Event - create(event, ui)

This event is triggered when the accordion is created. Where `event` is of type `Event`, and `ui` is of type `Object`. Possible values of `ui` are −

*   `header` − A jQuery object representing the active header.
*   `panel` − A jQuery object representing the active panel.

**Syntax**

```javascript
$( ".selector" ).accordion({
   create: function( event, ui ) {}
});
```

### 例子

以下示例演示了手风琴小部件中事件方法的用法。此示例演示了事件 `create`、`beforeActivate` 和 `activate` 的使用。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Accordion Example </title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $( "#accordion-6" ).accordion({
               create: function (event, ui) {
                  $("span#result").html ($("span#result").html () +
                     "<b>Created</b><br>");
               },

               beforeActivate : function (event, ui) {
                  $("span#result").html ($("span#result").html () +
                     ", <b>beforeActivate</b><br>");
               },

               activate: function (event, ui) {
                  $("span#result").html ($("span#result").html () +
                     "<b>activate</b><br>");
               }
            });
         });
      </script>

      <style>
         #accordion-6{font-size: 14px;}
      </style>
   </head>

   <body>
      <div id = "accordion-6">
         <h3>Tab 1</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore 
               magna aliqua. Ut enim ad minim veniam, quis nostrud 
               exercitation ullamco laboris nisi ut aliquip ex ea 
               commodo consequat. 
            </p>
         </div>
         <h3>Tab 2</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore 
               magna aliqua. Ut enim ad minim veniam, quis nostrud 
               exercitation ullamco laboris nisi ut aliquip ex ea 
               commodo consequat.    
            </p>
         </div>
         <h3>Tab 3</h3>
         <div>
            <p>
               Lorem ipsum dolor sit amet, consectetur adipisicing elit, 
               sed do eiusmod tempor incididunt ut labore et dolore 
               magna aliqua. Ut enim ad minim veniam, quis nostrud 
               exercitation ullamco laboris nisi ut aliquip ex ea 
               commodo consequat.    
            </p>
            <ul>
               <li>List item one</li>
               <li>List item two</li>
               <li>List item three</li>
            </ul>
         </div>
      </div>
      <hr />
      <span id = result></span>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `Accordionexample.htm` 中，并在支持 JavaScript 的标准浏览器中打开它，您还必须看到以下输出：

`/jqueryui/src/create_beforeactive_active.htm`

在这里，我们根据事件在底部显示文本。