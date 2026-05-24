# Material Design Lite - 图标

* * *

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和Behave增强功能，并将不同类型的复选框显示为图标。下表列出了可用的类别及其效果。

| 先生。 | 类名和描述 |
| 1 | **MDL 图标切换**将标签标识为 MDL 组件，并且在标签元素上是必需的。 |
| 2 | **mdl-js-图标切换**将基本 MDL Behave设置为标签，并且在标签元素上是必需的。 |
| 3 | **mdl-图标-toggle__input**将基本 MDL Behave设置为 icon-toggle，并且在输入元素 (icon-toggle) 上是必需的。 |
| 4 | **mdl-图标-toggle__label**将基本 MDL Behave设置为标题，并且在 i 元素（图标）上是必需的。 |
| 5 | **mdl-js-涟漪效应**设置波纹点击效果，可选；出现在标签元素上，而不是输入元素上（图标切换）。 |

## 例子

以下示例展示了如何使用**mdl-icon-toggle**类将不同类型的复选框显示为图标。

### mdl_icons.htm

[*现场演示*](http://tpcg.io/zMpCeh) *```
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
      <table>
         <tr><td>On Icon</td><td>Off Icon</td>
            <td>Disabled Icon</td></tr>
         <tr>
            <td> 
               <label class = "mdl-icon-toggle mdl-js-icon-toggle mdl-js-ripple-effect" 
                  for = "icon-toggle-1">
                  <input type = "checkbox" id = "icon-toggle-1" 
                     class = "mdl-icon-toggle__input" checked>
                  <i class = "mdl-icon-toggle__label material-icons">format_bold</i>
               </label>
            </td>

            <td>
               <label class = "mdl-icon-toggle mdl-js-icon-toggle mdl-js-ripple-effect" 
                  for = "icon-toggle-2">
                  <input type = "checkbox" id = "icon-toggle-2" 
                     class = "mdl-icon-toggle__input">
                  <i class = "mdl-icon-toggle__label material-icons">format_italic</i>
               </label>
            </td>

            <td>
               <label class = "mdl-icon-toggle mdl-js-icon-toggle mdl-js-ripple-effect" 
                  for = "icon-toggle-2">
                  <input type = "checkbox" id = "icon-toggle-2" 
                     class = "mdl-icon-toggle__input" disabled>
                  <i class = "mdl-icon-toggle__label material-icons">format_underline</i>
               </label>
            </td>
         </tr>
      </table>   

   </body>
</html>

```

## 结果

验证结果。

[/materialdesignlite/src/mdl_icons.htm](/materialdesignlite/src/mdl_icons.htm)*