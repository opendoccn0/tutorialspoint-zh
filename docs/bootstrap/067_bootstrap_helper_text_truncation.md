# Bootstrap - 文本截断

* * *

本章讨论 Bootstrap 提供的有助于截断长文本字符串的实用程序。文本截断功能允许您截断超出容器的长文本字符串，并在截断文本的末尾显示省略号 (...) 以指示还有更多文本可用。

*   这对于显示文本的空间有限的情况（例如在表格或卡片中）非常有用。

*   要截断 Bootstrap 5 中的文本，您可以使用**.text-truncate**类。

*   它需要**display: inline-block 或 display: block**。

*   此类可以添加到任何包含文本的元素，例如 <div> 或 <p> 元素。

**以下是如何使用.text-truncate**类的示例：

[examples/text_truncation.php](examples/text_truncation.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html lang="en">
    <head>
        <title>Bootstrap - Helper - Text truncation</title>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
        <h4>Text truncation example</h4>
        <!-- Block level -->
        <div class="row">
            <div class="col-3 text-truncate">
            The string of text seems to be very long, thus truncating it.
            </div>
        </div>
        <!-- Inline level -->
        <span class="d-inline-block text-truncate" style="max-width: 150px;">
            The string of text seems to be very long, thus truncating it.
        </span>
    </body>
</html>

```