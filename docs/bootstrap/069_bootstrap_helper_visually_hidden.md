# Bootstrap - 视觉隐藏

* * *

本章讨论 Bootstrap 提供的用于视觉隐藏任何元素的类，例如**.visually-hidden**和**.visually-hidden-focusable**。

*   Bootstrap 5 中的.visually **-hidden**类用于在视觉上隐藏元素，同时保持屏幕阅读器和其他辅助技术可以访问该元素。

*   .visually **-hidden-focusable**类默认用于在视觉上隐藏元素，但在获得焦点时（例如使用键盘时）显示它。

*   .visually **-hidden-focusable类也可以在容器****:focus-within**中使用。当容器的任何子元素获得焦点时，容器将被显示。

**测试可聚焦性**：使用键盘导航来测试元素的可聚焦性。按**T​​ab**键可在可聚焦元素中导航，按**Shift + Tab**可向后移动。

**让我们看一个关于.visually-hidden**和**.visually-hidden-focusable**类的用法的示例：

[examples/visually_hidden.php](examples/visually_hidden.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
    <head>
        <title>Bootstrap - Helper - Visually hidden</title>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
        <link href="https://getbootstrap.com/docs/5.3/assets/css/docs.css" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
        <h4>Visually hidden</h4><br><br>
        <h4 class="visually-hidden">Hidden title for screen readers</h4>
        <a class="visually-hidden-focusable" href="#content">Skip to home page</a>
        <div class="visually-hidden-focusable">A container with an <a href="#">element that is focusable</a>.</div>
    </body>
</html>

```