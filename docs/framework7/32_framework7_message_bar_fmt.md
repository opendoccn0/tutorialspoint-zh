# Framework7 - 消息栏

## 描述

Framework7 提供了特殊的可调整大小的工具栏来与应用程序中的消息传递系统配合使用。

以下代码显示了消息栏布局 -
```html
<div clas = "toolbar messagebar">
   <div clas = "toolbar-inner">
      <textarea placeholder = "Message"></textarea>
      <a href = "#" clas = "link">Send</a>
   </div>
</div>
```

在消息栏中，“页面”的内部非常重要，位于“消息内容”的右侧 -
```html
<div class = "page toolbar-fixed">
   <!-- messagebar -->
   <div class = "toolbar messagebar">
      <div class = "toolbar-inner">
         <textarea placeholder = "Message"></textarea>
         <a href = "#" class = "link">Send</a>
      </div>
   </div>

   <!-- messages-content -->
   <div class = "page-content messages-content">
      <div class = "messages">
         ... messages
      </div>
   </div>
</div>
```

您可以使用以下方法通过 JavaScript 初始化消息栏 -
```javascript
myApp.messagesbar(messagesbarContainer, parameters)
```

该方法有两个选项 -
*   `messagesbarContainer` - 它是必需的 HTML 元素或字符串，其中包含消息栏容器 HTML 元素。
*   `参数` - 它指定带有消息栏参数的对象。

例如 -
```javascript
var myMessagebar = app.messagebar('.messagebar', {
   maxHeight: 200
});
```

## 消息栏参数

`maxHeight` - 用于设置文本区域的最大高度，并将根据其文本量调整大小。参数类型为`number`，默认值为`null`。

## 消息栏属性

下表显示了消息栏属性 -

| 序列号 | 属性及说明 |
| :--- | :--- |
| 1 | `myMessagebar.params` 您可以通过传递的初始化参数指定对象。 |
| 2 | `myMessagebar.container` 您可以使用消息栏容器 HTML 元素指定 dom7 元素。 |
| 3 | `myMessagebar.textarea` 您可以使用 messagebar textarea HTML 元素指定 dom7 元素。 |

## 消息栏方法

下表显示了消息栏方法 -

| 序列号 | 方法与说明 |
| :--- | :--- |
| 1 | `myMessagebar.value(newValue);` 如果未指定`newValue`，它会设置消息栏文本区域值/文本并返回消息栏文本区域值。 |
| 2 | `myMessagebar.clear();` 它清除文本区域并更新/重置大小。 |
| 3 | `myMessagebar.destroy();` 它破坏消息栏实例。 |

## 使用 HTML 初始化 Messagebar

通过将`messagebar-init`类添加到`.messagebar`，您可以使用 HTML 初始化消息栏，而无需 JavaScript 方法和属性，并且可以使用`data-*`属性传递所需的参数。

以下代码指定使用 HTML 初始化消息栏 -
```html
<div class = "toolbar messagebar messagebar-init" data-max-height = "200">
   <div class = "toolbar-inner">
      <textarea placeholder = "Message"></textarea>
      <a href = "#" class = "link">Send</a>
   </div>
</div>
```

## 访问Messagebar的实例

如果使用 HTML 对其进行初始化，则可以访问消息栏实例；它是通过使用其容器元素的`f7Messagebar`属性来实现的。
```javascript
var myMessagebar = $$('.messagebar')[0].f7Messagebar;
// Now you can use it
myMessagebar.value('Hello world');
```

您可以查看 Messagebar 的示例，该[链接对此进行了解释](/framework7/framework7_messages.htm)。