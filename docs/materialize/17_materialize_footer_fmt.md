# 物化 - 页脚

Materialise 提供了特殊的类来表示各种类型的集合，其中集合表示一组相关的信息项。

| 序号 | 类名和描述 |
| :--- | :--- |
| 1 | `页脚`将 div 容器设置为页脚。 |
| 2 | `页脚版权`将 div 容器设置为页脚版权容器。 |

## 例子

以下示例演示了如何使用 `页脚` 类来展示示例页脚。

[*现场演示*](http://tpcg.io/jmtVWiZi)

```html
<html>
   <head>
      <title>The Materialize Collections Example</title>
         <meta name="viewport" content="width=device-width, initial-scale=1">
         <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
         <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/css/materialize.min.css">
         <script type="text/javascript" src="https://code.jquery.com/jquery-2.1.1.min.js"></script>
         <script src="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/js/materialize.min.js"></script>
   </head>
   <body class="container">
      <footer class="page-footer">
         <div class="row">
            <div class="col s12 m6 l6">
               <h5 class="white-text">Footer Content</h5>
            </div>
            <div class="col">
               <ul>
                  <li><a href="#" class="grey-text text-lighten-4 right">Help</a></li>
                  <li><a href="#" class="grey-text text-lighten-4 right">Privacy and Terms</a></li>
                  <li><a href="#" class="grey-text text-lighten-4 right">User Agreement</a></li>
               </ul>
            </div>
         </div>
         <div class="footer-copyright">
            <div class="container">
               © 2016 Copyright Information
               <a class="grey-text text-lighten-4 right" href="#!">Links</a>
            </div>
         </div>
      </footer>
   </body>
</html>
```

## 输出

验证输出。

![页脚内容](img/4819c43f46078c329110a67e91e2df5f.png)