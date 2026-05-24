# Bootstrap - 占位符

* * *

本章讨论占位符。占位符是指在用户输入某些数据或加载实际内容之前显示在输入字段或容器中的临时文本或图像。

占位符通常用于提供预期输入格式的提示或示例。它们用于应用程序的增强和定制。

需要记住的一些要点：

*   仅当输入字段或容器为空时才显示占位符。

*   占位符提供视觉提示并改善用户体验。

## 怎么运行的

*   可以使用**.placeholder**类和网格列（例如**.col-6** ）创建占位符，以设置占位符的宽度。

*   一旦将某些内容添加到文本区域，占位符就会消失并被输入的数据替换。

*   可以通过**::before**将附加样式应用于**.btn**，以便考虑**高度。**

*****   在其他情况下也可以扩展相同的模式，或者您可以在`**&nbsp;**`添加实际文本时在元素内添加以显示高度。**** 

 ****## 创建占位符

以下是如何创建占位符的示例：

[examples/placeholders_create.php](examples/placeholders_create.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html>
  <head>
    <title>Bootstrap - Placeholders</title>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <body>
    <div class="container">
      <h4>Placeholders example</h4>
      <div class="card">
        <img src="/bootstrap/images/template.jpg" class="card-img-top" alt="...">

        <div class="card-body">
          <h5 class="card-title">Card without placeholders</h5>
          <p class="card-text">An example showing a card without the placeholders.</p>
          <a href="#" class="btn btn-primary">Go</a>
        </div>
      </div>
      <div class="card" aria-hidden="true">
        <img src="/bootstrap/images/template.jpg" class="card-img-top" alt="...">
        <div class="card-body">
          <h5 class="card-title">
            Card with placeholders
          </h5>
          <p class="card-text">
            <span class="placeholder col-2"></span>
            <span class="placeholder col-4"></span>
            <span class="placeholder col-6"></span>
            <span class="placeholder col-5"></span>
            <span class="placeholder col-8"></span>
          </p>
          <a class="btn btn-primary disabled placeholder col-2"></a>
        </div>
      </div>
  </body>
</html>

```

为了使占位符对屏幕阅读器隐藏，请使用**aria-hidden="true"**。让我们看一个例子：

[examples/placeholders_create_hidden.php](examples/placeholders_create_hidden.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html>
    <head>
        <title>Bootstrap - Placeholders</title>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
        <div class="container">
          <h4>Placeholder hidden</h4>
          <p><span class="placeholder col-7"></span></p>
          <p><span class="placeholder col-4"></span></p>
          <p aria-hidden="true">
            <span class="placeholder col-6"></span>
          </p>
          <span class="placeholder col-4"></span>
        </div>
    </body>
</html>

```

## 占位符 - 宽度

占位符的宽度可以通过网格列类（例如**col-6**）、实用程序（例如**w-50**）或内联样式（例如**style="width: 75%;" ）进行修改。**。

让我们看一下修改占位符宽度的示例：

[examples/placeholders_width.php](examples/placeholders_width.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html>
    <head>
        <title>Bootstrap - Placeholders</title>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
        <div class="container">
          <h4>Placeholders example - width</h4>
          <p><span class="placeholder col-2"></span></p>
          <p><span class="placeholder col-4 w-25"></span></p>
          <p><span class="placeholder col-4 w-50"></span></p>
          <p><span class="placeholder" style="width: 75%;"></span></p>
        </div>
    </body>
</html>

```

## 占位符 - 颜色

可以使用自定义颜色或实用程序类将颜色添加到占位符。.placeholder默认使用**currentColor** **。**

让我们看一个为占位符设置颜色的示例：

[examples/placeholders_color.php](examples/placeholders_color.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html>
    <head>
        <title>Bootstrap - Placeholders</title>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
      <div class="container">
        <h4>Placeholders example - color</h4>
        <p><span class="placeholder col-7"></span></p>
        <p><span class="placeholder col-4 bg-primary"></span></p>
        <span class="placeholder col-4 bg-info"></span>
        <p><span class="placeholder col-6 bg-danger"></span></p>
        <p><span class="placeholder col-8 bg-warning"></span></p>
      </div>
    </body>
</html>

```

## 占位符 - 尺寸

可以使用修饰符（例如**.placeholder-lg、.placeholder-sm**或**.placeholder-xs ）**自定义占位符的大小，因为占位符的大小取决于父元素的样式。

让我们看一个占位符大小调整的示例：

[examples/placeholders_sizing.php](examples/placeholders_sizing.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html>
    <head>
        <title>Bootstrap - Placeholders</title>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
      <div class="container">
        <h4>Placeholders example - sizing</h4>
        <p><span class="placeholder col-2 "></span></p>
        <p><span class="placeholder col-4 placeholder-lg"></span></p>
        <p><span class="placeholder col-4 placeholder-sm"></span></p>
        <p><span class="placeholder col-6 placeholder-xs"></span></p>
      </div>
    </body>
</html>

```

## 占位符 - 动画

占位符可以使用类**.placeholder-glow**或**.placeholder-wave**进行动画处理。

让我们看一个向占位符添加动画的示例：

[examples/placeholders_animation.php](examples/placeholders_animation.php)

### 例子

**您可以使用“编辑并运行”**选项编辑并尝试运行此代码。

```
<!DOCTYPE html>
<html>
    <head>
        <title>Bootstrap - Placeholders</title>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/css/bootstrap.min.css" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha3/dist/js/bootstrap.bundle.min.js"></script>
    </head>
    <body>
      <div class="container">
        <h4>Placeholders example - animation</h4>
        <!--placeholder-glow-->
        <p class="placeholder-glow">
          <span class="placeholder col-10"></span>
        </p>
        <!--no animation-->
        <p><span class="placeholder col-10 "></span></p>
        <!--placeholder-wave-->
        <p class="placeholder-wave">
          <span class="placeholder col-10"></span>
        </p>
      </div>
    </body>
</html>

```****