# Bootstrap - 交互

* * *

本章讨论改变用户与网站内容交互方式的 Bootstrap 实用程序类。

## 文本选择

本节演示 Bootstrap 实用程序类**user-select-***如何更改用户交互期间选择内容的方式。

[examples/interaction_text_selection.php](examples/interaction_text_selection.php)

### 例子

**您可以使用编辑和运行**选项编辑并尝试运行此代码。

```
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <title>Bootstrap - Interactions</title>
      <meta charset="UTF-8">
      <meta http-equiv="X-UA-Compatible" content="IE=edge">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
      <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
        <p class="user-select-all">When the user clicks on this paragraph, the entire text will be selected.</p>
        <p class="user-select-auto">The select behavior of this paragraph is set to its default state.</p>
        <p class="user-select-none">When the user clicks on this paragraph, it will not be selectable.</p>
    </body>
    </html>

```

## 指针事件

Bootstrap 类**.pe-none**和**.pe-auto**类可防止和启用元素交互，如以下示例所示。

[examples/interactions_pointer_events.php](examples/interactions_pointer_events.php)

### 例子

**您可以使用编辑和运行**选项编辑并尝试运行此代码。

```
  <!DOCTYPE html>
  <html lang="en">
  <head>
    <title>Bootstrap - Interactions</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <p>Use the "pe-none" class to make the <a href="#" class="pe-none" tabindex="-1" aria-disabled="true">link</a> inactive.</p>
    <p>Use the "pe-auto" class to make the <a href="#" class="pe-auto">link</a> active.</p>
    <p class="pe-none"><a href="#" tabindex="-1" aria-disabled="true">This link </a> is not active due to the inherited pointer-events property. Now, <a href="#" class="pe-auto">This link</a> is an active.</p>
  </body>
  </html>

```

*   .pe **-none**类及其应用的pointer-events CSS 属性旨在禁用专门与指针（例如鼠标、手写笔或触摸输入）的交互。**默认情况下，带有.pe-none 的**链接和控件仍然有效且可供键盘用户访问。

*   为了实现对键盘用户的完全中和，可以为键盘用户包含附加属性。这些属性可能包括**tabindex="-1"**以防止键盘焦点，**aria-disabled="true"**以指示辅助技术的禁用状态，并且还可以利用 JavaScript 来完全防止对其进行任何操作。

如果可能的话，可以用更简单的方式来完成：

*   **对于表单控件**：您可以在 HTML 中添加**禁用属性。**

*   **对于链接**：从链接中删除“href”属性，有效地使它们成为非交互式元素或占位符元素。