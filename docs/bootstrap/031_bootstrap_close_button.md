# Bootstrap - 关闭按钮

* * *

本章将讨论 Bootstrap 关闭按钮。关闭按钮用于关闭模态、警报和弹出窗口等内容。

## 基本示例

*   使用**.btn-close**创建关闭按钮。默认样式是可定制的。

*   更改 Sass 变量以更改**背景图像**并使用**aria-label**添加屏幕阅读器的文本。

[examples/closebutton_basic_example.php](examples/closebutton_basic_example.php)

### 例子

**您可以使用编辑和运行**选项编辑并尝试运行此代码。

```
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <title>Bootstrap - Close Button</title>
      <meta charset="UTF-8">
      <meta http-equiv="X-UA-Compatible" content="IE=edge">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
      <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
      <div class="container mt-2">
        Close Notification
        <button type="button" class="btn-close" aria-label="Close"></button>
      </div>
    </body>
    </html>

```

## 禁用状态

*   *禁用具有禁用*属性的关闭按钮。Bootstrap 还应用**指针事件：none；**和**用户选择：无；**以防止触发悬停和活动状态。

*   **禁用的关闭按钮的不透明度**已更改。

[examples/closebutton_disabled_state.php](examples/closebutton_disabled_state.php)

### 例子

**您可以使用编辑和运行**选项编辑并尝试运行此代码。

```
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <title>Bootstrap - Close Button</title>
      <meta charset="UTF-8">
      <meta http-equiv="X-UA-Compatible" content="IE=edge">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
      <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
      <div class="container mt-2">
        Close Notification
        <button type="button" class="btn-close" disabled aria-label="Close"></button>
      </div>
    </body>
    </html>

```

## 深色版本

> 做记录！从 v5.3.0 开始，.btn-close-white 类已弃用**。**使用**data-bs-theme="dark"**作为关闭按钮颜色模式。

要反转关闭按钮，请将**data-bs-theme="dark"**添加到**.btn-close**类或其父元素中。filter**属性**用于反转**背景图像**。

[examples/closebutton_dark_variant.php](examples/closebutton_dark_variant.php)

### 例子

**您可以使用编辑和运行**选项编辑并尝试运行此代码。

```
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <title>Bootstrap - Close Button</title>
      <meta charset="UTF-8">
      <meta http-equiv="X-UA-Compatible" content="IE=edge">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
      <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
        Close Notification
        <button type="button" class="btn-close" data-bs-theme="dark" aria-label="Close"></button>
        <button type="button" class="btn-close" data-bs-theme="dark" disabled aria-label="Close"></button>
    </body>
    </html>

```