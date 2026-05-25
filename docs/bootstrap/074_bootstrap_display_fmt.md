# Bootstrap - 显示

本章讨论Bootstrap 的`display`属性。

在Bootstrap中，`display`属性用于控制元素的可见性和行为。它允许您定义元素在文档布局中的呈现和定位方式。

## 符号

*   适用于所有断点（从`xs`到`xxl`）的实用程序类没有任何断点缩写。
*   这些类是从`min-width: 0`实现的；并且不受媒体查询的限制。
*   其余断点确实包含断点的缩写。

以下格式用于命名`display`类：

*   `.d-{value}`代表`xs`，例如`.d-none`。
*   `.d-{breakpoint}-{value}`用于`sm`、`md`、`lg`、`xl`和`xxl`，如`.d-lg-none`设置`display: none;`在`LG`、`XL`和`XXL`屏幕上。

`{value}`可以是以下之一：

*   `none`
*   `inline`
*   `inline-block`
*   `block`
*   `grid`
*   `inline-grid`
*   `table`
*   `table-cell`
*   `table-row`
*   `flex`
*   `inline-flex`

`display`属性取的一些值如下：

*   `.d-none`：此值完全隐藏元素，使其不可见并且不占用布局中的任何空间。
*   `.d-inline`：该值使元素的行为类似于内联元素，允许其他元素与它一起显示在同一行上。
*   `.d-block`：此值使元素的行为类似于块级元素，导致它从新行开始并占据全部可用宽度。
*   `.d-inline-block`：该值结合了内联元素和块元素的特征。该元素内联显示，允许其他元素与其一起显示。

让我们看一个`.d-inline`的例子：

[examples/display_inline.php](examples/display_inline.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```html
<!DOCTYPE html>
<html>
    <head>
       <title>Bootstrap - Display</title>
       <meta charset="UTF-8">
       <meta http-equiv="X-UA-Compatible" content="IE=edge">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
       <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
      <div class="container m-3 p-5">
        <div class="d-inline m-2 p-4 text-bg-success">d-inline - success</div>
        <div class="d-inline p-4 text-bg-warning">d-inline - warning</div>
      </div>
    </body>
</html>
```

让我们看一个`.d-block`的例子：

[examples/display_block.php](examples/display_block.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```html
<!DOCTYPE html>
<html>
    <head>
       <title>Bootstrap - Display</title>
       <meta charset="UTF-8">
       <meta http-equiv="X-UA-Compatible" content="IE=edge">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
       <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
      <div class="container mt-3">
        <h4>Display - block</h4>
        <span class="d-block p-4 text-bg-info">d-block used for info</span>
        <span class="d-block p-4 text-bg-primary">d-block used for primary</span>
      </div>
    </body>
</html>
```

## 隐藏元素

为了隐藏元素，请使用`.d-none`类或`.d-{sm, md, lg, xl, xxl}`类之一。

| 屏幕尺寸 | 类 |
| --- | --- |
| 全部隐藏 | `.d-none` |
| 仅在 xs 上隐藏 | `.d-none` 和 `.d-sm-block` |
| 仅在 sm 上隐藏 | `.d-sm-none` 和 `.d-md-block` |
| 仅在 md 上隐藏 | `.d-md-none` 和 `.d-lg-block` |
| 仅在 lg 上隐藏 | `.d-lg-none` 和 `.d-xl-block` |
| 仅在 xl 上隐藏 | `.d-xl-none` 和 `.d-xxl-block` |
| 仅隐藏在 xxl 上 | `.d-xxl-none` |
| 全部可见 | `.d-block` |
| 在 xs 上可见 | `.d-block` 和 `.d-sm-none` |
| 在 sm 上可见 | `.d-none` `.d-sm-block` `.d-md-none` |
| MD 上可见 | `.d-none` `.d-md-block` `.d-lg-none` |
| 在lg上可见 | `.d-none` `.d-lg-block` `.d-xl-none` |
| 在 xl 上可见 | `.d-none` `.d-xl-block` `.d-xxl-none` |
| 在 xxl 上可见 | `.d-none` `.d-xxl-block` |

让我们看一个在小于`lg`的屏幕上隐藏显示的示例：

**注意：**请调整屏幕大小才能看到更改后的效果。

[examples/display_hide.php](examples/display_hide.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Bootstrap - Display</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <div class="container mt-3">
     <h4>Hide - display</h4>
     <!--Hide display on smaller than lg-->
     <div class="d-lg-none bg-warning">Hide on lg (large) and wider screens</div>
     <div class="d-none d-lg-block bg-info">Visible on screens smaller than xl (extra-large)</div>
    </div>
  </body>
</html>
```

## 打印显示

您可以使用我们的打印显示实用程序类修改专门用于打印目的的元素的`display`值。这些类提供与响应式`.d-*`实用程序相同的`display`值的支持。

以下是可用于打印显示的实用程序列表：

*   `.d-print-none`
*   `.d-print-inline`
*   `.d-print-inline-block`
*   `.d-print-block`
*   `.d-print-grid`
*   `.d-print-inline-grid`
*   `.d-print-table`
*   `.d-print-table-row`
*   `.d-print-table-cell`
*   `.d-print-flex`
*   `.d-print-inline-flex`

`display`类和`print`类可以组合使用。让我们看一个例子：

**注意：**请调整屏幕大小才能看到更改后的效果。

[examples/display_print.php](examples/display_print.php)

### 例子

您可以使用“编辑并运行”选项编辑并尝试运行此代码。

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Bootstrap - Display</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <div class="container m-3 p-3">
     <h4>Print - display</h4>
     <!--display on print and hide on screen-->
     <div class="d-none d-print-block bg-primary-subtle p-3">Hide on screen and display on print only</div>
     <!--display on screen and hide on print-->
     <div class="d-print-none bg-warning p-3">Hide on print and display on screen only</div>
     <!--display upto large screen and show always on print-->
     <div class="d-none d-lg-block d-print-inline bg-danger-subtle p-3">Always display on print and hide up to large screen</div>
    </div>
  </body>
</html>
```