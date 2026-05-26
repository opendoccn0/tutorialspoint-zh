# Materialise - 芯片

Materialise 提供了一个称为`Chip`的特殊组件，它可用于表示一小组信息。例如，联系人、标签等。

| 先生。 | 类名和描述 |
| :--- | :--- |
| 1 | **芯片**将`div`容器设置为一个`chip`。 |

## 例子

以下示例演示了如何使用芯片类来展示创建各种类型的标签。

[现场演示](http://tpcg.io/bxZVMXzq)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>The Materialize Chips Example</title>
         <meta name="viewport" content="width=device-width, initial-scale=1">
         <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
         <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/css/materialize.min.css">
         <script type="text/javascript" src="https://code.jquery.com/jquery-2.1.1.min.js"></script>
         <script src="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/js/materialize.min.js"></script>
   </head>
   <body class="container">
      <div class="chip">
         <img alt="HTML5" src="html5-mini-logo.jpg">HTML 5
      </div>
      <div class="chip">
         HTML 5<i class="material-icons">close</i>
      </div>
   </body>
</html>
```

## 输出

验证输出。

![超文本标记语言](img/98fe1c39f594d74f8d3dfd12da2dd589.png)