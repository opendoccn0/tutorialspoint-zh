# Material Design Lite - 开关

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和行为增强功能，并将不同类型的复选框显示为开关。下表列出了可用的类别及其效果。

| 序号 | 类名和描述 |
| :--- | :--- |
| 1 | `MDL开关`将标签标识为 MDL 组件，并且在标签元素上是必需的。 |
| 2 | `mdl-js-switch`将基本 MDL 行为设置为标签，并且在标签元素上是必需的。 |
| 3 | `mdl-switch__input`设置要切换的基本 MDL 行为，并且在输入元素（开关）上是必需的。 |
| 4 | `mdl-switch__label`将基本 MDL 行为设置为标题，并且在输入元素（标题）上是必需的。 |
| 5 | `mdl-js-ripple-effect`设置波纹点击效果，可选；出现在标签元素上，而不是输入元素（开关）上。 |

## 例子

以下示例将帮助您了解 `mdl-switch` 类的使用以及不同类型的复选框作为开关。

### mdl_switches.htm

[*现场演示*](http://tpcg.io/Y9MQQk)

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
   </head>

<body>
      <table>
         <tr><td>On Switch</td><td>Off Switch</td>
            <td>Disabled Switch</td></tr>
         <tr>
            <td> 
               <label class = "mdl-switch mdl-js-switch mdl-js-ripple-effect" 
                  for = "switch-1">
                  <input type = "checkbox" id = "switch-1" 
                     class = "mdl-switch__input" checked>
               </label>
            </td>

<td>
               <label class = "mdl-switch mdl-js-switch mdl-js-ripple-effect" 
                  for = "switch-2">
                  <input type = "checkbox" id = "switch-2" 
                     class = "mdl-switch__input">           
               </label>
            </td>

<td>
               <label class = "mdl-switch mdl-js-switch mdl-js-ripple-effect" 
                  for = "switch-2">
                  <input type = "checkbox" id = "switch-2" 
                     class = "mdl-switch__input" disabled>
               </label>
            </td>
         </tr>
      </table>   
   </body>
</html>
```

## 结果

验证结果。

`/materialdesignlite/src/mdl_switches.htm`