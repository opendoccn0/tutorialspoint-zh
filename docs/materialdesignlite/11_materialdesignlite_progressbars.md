# Material Design Lite - 进度条

* * *

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和Behave增强功能并显示不同类型的进度条。下表提到了可用的类别及其效果。

| 先生。 | 类名和描述 |
| 1 | **mdl-js-进度**将基本 MDL Behave设置为进度指示器，并且是必需的类。 |
| 2 | **mdl-进度__不确定**将动画设置为进度指示器，是一个可选类。 |

## 例子

以下示例将帮助您了解如何使用**mdl-js-progress**类来显示不同类型的进度条。

### mdl_progressbars.htm

[*现场演示*](http://tpcg.io/mDIw3b) *```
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
      <h4>Default Progress bar</h4>
      <div id = "progressbar1" class = "mdl-progress mdl-js-progress"></div>
      <h4>Indeterminate Progress bar</h4>
      <div id = "progressbar2" 
         class = "mdl-progress mdl-js-progress mdl-progress__indeterminate"></div>
      <h4>Buffering Progress bar</h4>
      <div id = "progressbar3" class = "mdl-progress mdl-js-progress"></div>

      <script language = "javascript">
         document.querySelector('#progressbar1').addEventListener('mdl-componentupgraded', 
            function() {
            this.MaterialProgress.setProgress(44);
         });
         document.querySelector('#progressbar3').addEventListener('mdl-componentupgraded', 
            function() {
            this.MaterialProgress.setProgress(33);
            this.MaterialProgress.setBuffer(87);
         });
      </script>

   </body>
</html>

```

## 结果

验证结果。

[/materialdesignlite/src/mdl_progressbars.htm](/materialdesignlite/src/mdl_progressbars.htm)*