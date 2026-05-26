# Materialize - 按钮

Materialise 提供了不同的 CSS 类，以对按钮应用各种预定义的视觉和Behave增强功能。下表提到了可用的类别及其效果。

| 先生。 | 类名和描述 |
| --- | --- |
| 1 | `btn` 将按钮或锚点设置为 Materialize 按钮（必需）。设置按钮的凸起显示效果。 |
| 2 | `btn-floating` 创建一个圆形按钮。 |
| 3 | `btn-flat` 设置按钮平面显示效果，默认。 |
| 4 | `btn-large` 创建大按钮。 |
| 5 | `disabled` 创建一个禁用按钮。 |
| 6 | `type="submit"` 将锚点或按钮表示为主按钮。 |
| 7 | `waves-effect` 设置波纹点击效果，可以与任何其他类结合使用。 |

## 例子

以下示例演示了如何使用 `mdl-button` 类来显示不同类型的按钮。

[现场演示](http://tpcg.io/gqMiiSGn)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>The Materialize Buttons Example</title>
         <meta name="viewport" content="width=device-width, initial-scale=1">
         <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
         <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/css/materialize.min.css">
         <script type="text/javascript" src="https://code.jquery.com/jquery-2.1.1.min.js"></script>
      <script src="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/js/materialize.min.js"></script>
   </head>
   <body class="container">
      <div class="card-panel">
         <h5>Raised Buttons</h5>
         <button class="btn waves-effect waves-teal">Add</button></td>
         <button class="btn waves-effect waves-teal"><i class="material-icons left">add</i>Add</button></td>
         <button class="btn waves-effect waves-teal"><i class="material-icons right">add</i>Add</button></td>
         <button class="btn waves-effect waves-teal disabled">Add</button></td>
      </div>
      <div class="card-panel">
         <h5>Flat Buttons</h5>
         <button class="btn-flat waves-effect waves-teal">Add</button></td>
         <button class="btn-flat waves-effect waves-teal disabled" ><i class="material-icons left">add</i>Add</button></td>
      </div>
      <div class="card-panel">
         <h5>Floating Buttons</h5>
         <a class="btn-floating waves-effect waves-light red"><i class="material-icons">add</i></a>
         <a class="btn-floating waves-effect waves-light red disabled" ><i class="material-icons">add</i></a>
      </div>
      <div class="card-panel">
         <h5>Primary Buttons</h5>
         <button class="btn waves-effect waves-light red" type="submit">Send<i class="material-icons right">send</i></button>
         <button class="btn waves-effect waves-light red disabled" type="submit" >Cancel<i class="material-icons right">cancel</i></button>
      </div>
      <div class="card-panel">
         <h5>Large Buttons</h5>
         <a class="btn-floating btn-large waves-effect waves-light red"><i class="material-icons">add</i></a>
         <a class="btn-floating btn-large waves-effect waves-light red disabled"><i class="material-icons">add</i></a>
      </div>
   </body>
</html>
```

## 输出

验证输出。

![凸起按钮](img/6392ceecbe8bccb5c3528b66eba40515.png)