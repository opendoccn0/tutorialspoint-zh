# 物化 - 波浪

Materialise 使用外部库 Waves 来创建 Material Design 中概述的墨水效果。下表提到了可用的类别及其效果。

| 先生。 | 类名和描述 |
| --- | --- |
| 1 | `波浪效应`在控件上应用波浪效果。 |
| 2 | `波光`应用白色波浪效果。 |
| 3 | `波浪红`应用红色波浪效果。 |
| 4 | `波浪绿`应用绿色波浪效果。 |
| 5 | `波浪-黄`应用黄色波浪效果。 |
| 6 | `波浪-橙色`应用橙色波浪效果。 |
| 7 | `波浪紫`应用紫色波浪效果。 |
| 8 | `波浪-青色`应用青色波浪效果。 |

## 例子

以下是在按钮上使用波浪效果的示例。

[现场演示](http://tpcg.io/vrzyYUMT)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>The Materialize Waves Effects Example</title>
         <meta name="viewport" content="width=device-width, initial-scale=1">
         <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
         <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/css/materialize.min.css"> 
         <script type="text/javascript" src="https://code.jquery.com/jquery-2.1.1.min.js"></script>
         <script src="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/js/materialize.min.js"></script>
   </head>
   <body class="container">
      <h3>Waves Effects Demo</h3>
         <div class="collection waves-color-demo">
            <div class="collection-item">
            <code class=" language-markup">Default</code>
            <a href="#!" class="`waves-effect` `btn` `secondary-content`">Click Me!</a>
         </div>
         <div class="collection-item">
            <code class=" language-markup">`waves-light`</code>
            <a href="#!" class="`waves-effect` `waves-light` `btn` `secondary-content`">Click Me!</a>
         </div>
         <div class="collection-item">
            <code class=" language-markup">`waves-red`</code>
            <a href="#!" class="`waves-effect` `waves-red` `btn` `secondary-content`">Click Me!</a>
         </div>
         <div class="collection-item">
            <code class=" language-markup">`waves-yellow`</code>
            <a href="#!" class="`waves-effect` `waves-yellow` `btn` `secondary-content`">Click Me!</a>
         </div>
         <div class="collection-item">
            <code class=" language-markup">`waves-orange`</code>
            <a href="#!" class="`waves-effect` `waves-orange` `btn` `secondary-content`">Click Me!</a>
         </div>
         <div class="collection-item">
            <code class=" language-markup">`waves-purple`</code>
            <a href="#!" class="`waves-effect` `waves-purple` `btn` `secondary-content`">Click Me!</a>
         </div>
         <div class="collection-item">
            <code class=" language-markup">`waves-green`</code>
            <a href="#!" class="`waves-effect` `waves-green` `btn` `secondary-content`">Click Me!</a>
         </div>
         <div class="collection-item">
            <code class=" language-markup">`waves-teal`</code>
            <a href="#!" class="`waves-effect` `waves-teal` `btn` `secondary-content`">Click Me!</a>
         </div>
      </div>
   </body>
</html>
```

## 输出

验证输出。

![物化波](img/b90ce0d80296f33f0e04b351a0a4aff1.png)