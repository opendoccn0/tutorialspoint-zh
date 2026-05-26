# Material Design Lite - 复选框

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和行为增强功能并显示不同类型的复选框。下表列出了可用的类别及其效果。

| 序号 | 类名和描述 |
| :--- | :--- |
| 1 | `mdl-checkbox` 将标签标识为 MDL 组件，并且在标签元素上是必需的。 |
| 2 | `mdl-js-checkbox` 将基本 MDL 行为设置为标签，并且在标签元素上是必需的。 |
| 3 | `mdl-checkbox__input` 将基本 MDL 行为设置为复选框，并且在输入元素（复选框）上是必需的。 |
| 4 | `mdl-checkbox__label` 将基本 MDL 行为设置为标题，并且在 span 元素（标题）上是必需的。 |
| 5 | `mdl-js-ripple-effect` 设置波纹点击效果，可选；出现在标签元素上，而不是输入元素（复选框）上。 |

## 例子

以下示例将帮助您了解如何使用 `mdl-checkbox` 类来显示不同类型的复选框。

### mdl_checkboxes.htm

[现场演示](http://tpcg.io/1QMbkY)

```html
<html>
   <head>
      <script 
         src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">

      <script language = "javascript">
         function showMessage(value) {
            document.getElementById("message").innerHTML  =  value;
         }	  
      </script>
   </head>

   <body>
      <table>
         <tr><td>Default CheckBox</td><td>CheckBox with Ripple Effect</td>
            <td>Disabled CheckBox</td></tr>

         <tr>
            <td> 
               <label class = "mdl-checkbox mdl-js-checkbox" for = "checkbox1">
                  <input type = "checkbox" id = "checkbox1" 
                     class = "mdl-checkbox__input" checked>
                  <span class = "mdl-checkbox__label">Married</span>
               </label>
            </td>

            <td>
               <label class = "mdl-checkbox mdl-js-checkbox mdl-js-ripple-effect" 
                  for = "checkbox2">
                  <input type = "checkbox" id = "checkbox2" class = "mdl-checkbox__input">
                  <span class = "mdl-checkbox__label">Single</span>
               </label>	  
            </td>

            <td>
               <label class = "mdl-checkbox mdl-js-checkbox" for = "checkbox3">
                  <input type = "checkbox" id = "checkbox3" 
                     class = "mdl-checkbox__input" disabled>
                  <span class = "mdl-checkbox__label">Don't know (Disabled)</span>
               </label>	   
            </td>
         </tr>
      </table>
   </body>
</html>
```

## 结果

验证结果。

[/materialdesignlite/src/mdl_checkboxes.htm](/materialdesignlite/src/mdl_checkboxes.htm)