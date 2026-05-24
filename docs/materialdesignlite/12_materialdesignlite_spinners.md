# Material Design Lite - 旋转器

* * *

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和Behave增强功能并显示不同类型的微调器。下表列出了可用的类别及其效果。

| 先生。 | 类名和描述 |
| 1 | **MDL 旋转器**将容器标识为 MDL spinner 组件，并且是必需的类。 |
| 2 | **mdl-js-spinner**将基本 MDL Behave设置为 spinner，并且是必需的类。 |
| 3 | **活跃**显示微调器并为其设置动画，并且是可选的。 |
| 4 | **mdl-spinner--单色**使用单一颜色而不是改变颜色并且是可选的。 |

## 例子

**以下示例将帮助您了解mdl-spinner**类的使用以及不同类型的微调器。

### mdl_spinners.htm

[*现场演示*](http://tpcg.io/mDBmKn) *```
<html>
   <head>
      <script 
         src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">	  
   </head>

   <body>
      <h4>Default Spinner</h4>
      <div class = "mdl-spinner mdl-js-spinner is-active"></div>
      <h4>Single Color Spinner</h4>
      <div class = "mdl-spinner mdl-spinner--single-color mdl-js-spinner is-active"></div>
   </body>
</html>

```

## 结果

验证结果。

[/materialdesignlite/src/mdl_spinners.htm](/materialdesignlite/src/mdl_spinners.htm)*