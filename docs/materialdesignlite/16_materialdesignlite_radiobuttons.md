# Material Design Lite - 单选按钮

* * *

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和Behave增强功能并显示不同类型的单选按钮。下表列出了可用的类别及其效果。

| 先生。 | 类名和描述 |
| 1 | **MDL电台**将标签标识为 MDL 组件，并且在标签元素上是必需的。 |
| 2 | **mdl-js-无线电**将基本 MDL Behave设置为标签，并且在标签元素上是必需的。 |
| 3 | **mdl-radio__button 按钮**将基本 MDL Behave设置为单选，并且在输入元素（单选按钮）上是必需的。 |
| 4 | **mdl-radio__label**将基本 MDL Behave设置为标题，并且在 span 元素（标题）上是必需的。 |
| 5 | **mdl-js-涟漪效应**设置波纹点击效果，可选；出现在标签元素上，而不是输入元素（单选按钮）上。 |

## 例子

以下示例将帮助您了解如何使用 mdl-slider 类来显示不同类型的单选按钮。

### mdl_radio.htm

[*现场演示*](http://tpcg.io/1YGYol) *```
<html>
   <head>
      <script 
         src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">	  

      <script langauage = "javascript">
         function showMessage(value) {
            document.getElementById("message").innerHTML  =  value;
         }	  
      </script>
   </head>

   <body>
      <table>
         <tr><td>Default Radio Button</td><td>Radio Button with Ripple Effect</td>
            <td>Disabled Radio Button</td></tr>
         <tr>
            <td> 
               <label class = "mdl-radio mdl-js-radio" for = "option1">
                  <input type = "radio" id = "option1" name = "gender" 
                     class = "mdl-radio__button" checked>
                  <span class = "mdl-radio__label">Male</span>
               </label>
            </td>

            <td>
               <label class = "mdl-radio mdl-js-radio mdl-js-ripple-effect" 
                  for = "option2">
                  <input type = "radio" id = "option2" name = "gender" 
                     class = "mdl-radio__button" >
                  <span class = "mdl-radio__label">Female</span>
               </label>
            </td>

            <td>
               <label class = "mdl-radio mdl-js-radio" for = "option3">
                  <input type = "radio" id = "option3" name = "gender" 
                     class = "mdl-radio__button" disabled>
                  <span class = "mdl-radio__label">Don't know (Disabled)</span>
               </label>      
            </td>
         </tr>
      </table>   

   </body>
</html>

```

## 结果

验证结果。

[/materialdesignlite/src/mdl_radio.htm](/materialdesignlite/src/mdl_radio.htm)*