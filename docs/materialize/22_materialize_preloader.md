# Materialise - 预加载器

* * *

Materialise 提供了各种 CSS 类来应用各种预定义的视觉和Behave增强功能来显示各种类型的预加载器或进度条。下表提到了可用的类别及其效果。

| 先生。 | 类名和描述 |
| 1 | **进步**将元素标识为进度组件。div 元素必需。 |
| 2 | **确定的**将基本的 Materialise Behave设置为进度指示器。 |
| 3 | **不定**将动画设置为进度指示器。 |

## 例子

以下是以不同方式使用预加载器的示例。

[*现场演示*](http://tpcg.io/yvgcqAWz) *```
<html>
   <head>
      <title>The Materialize Preloader Example</title>
         <meta name="viewport" content="width=device-width, initial-scale=1">
         <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
         <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/css/materialize.min.css">
         <script type="text/javascript" src="https://code.jquery.com/jquery-2.1.1.min.js"></script>
         <script src="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/js/materialize.min.js"></script>
   </head>
   <body class="container">
      <h4>Default Preloader</h4>
      <div class="progress">
         <div class="determinate" style="width: 50%"></div>
      </div>
      <h4>Indeterminate Preloader</h4> 
         <div class="progress">
      <div class="indeterminate"></div>
    </div>
    <h4>Circular Preloader</h4>
      <div class="preloader-wrapper big active">
         <div class="spinner-layer spinner-blue-only">
         <div class="circle-clipper left">
               <div class="circle"></div>
            </div>
            <div class="gap-patch">
               <div class="circle"></div>
            </div>
            <div class="circle-clipper right">
               <div class="circle"></div>
            </div>
         </div>
      </div>
   </body>
</html>

```

## 输出

验证输出。

![物化预加载器](img/73258c6b14417fe1c4828e9c6077c56b.png)*