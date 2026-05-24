# Material Design Lite - 菜单

* * *

MDL 提供了一系列 CSS 类来应用各种预定义的视觉和Behave增强功能并显示不同类型的菜单。下表列出了可用的类别及其效果

| 先生。 | 类名和描述 |
| 1 | **MDL 按钮**将按钮标识为 MDL 组件，并且在按钮元素上是必需的。 |
| 2 | **mdl-js-按钮**将基本 MDL Behave设置为按钮，并且在按钮元素上是必需的。 |
| 3 | **MDL-按钮--图标**将图标设置为按钮，并且在按钮元素上是必需的。 |
| 4 | **材料图标**将 span 标识为材质图标，并且是内联元素所必需的。 |
| 5 | **MDL菜单**将无序列表容器标识为 MDL 组件，并且在 ul 元素上是必需的。 |
| 6 | **mdl-js-菜单**将基本 MDL Behave设置为菜单，并且是 ul 元素所必需的。 |
| 7 | **mdl菜单__item**将按钮识别为 MDL 菜单选项并设置列表项元素所需的基本 MDL Behave。 |
| 8 | **mdl-js-涟漪效应**为选项链接设置波纹点击效果，可选；无序列表元素上必需的。 |
| 9 | **mdl-菜单--左上角**设置菜单位置在按钮上方，菜单左边缘与按钮对齐，可选；无序列表元素上必需的。 |
| 10 | **（没有任何）**默认情况下，菜单位于按钮下方，与按钮左边缘对齐。 |
| 11 | **mdl-菜单--右上角**菜单位于按钮上方，与按钮右边缘对齐，可选，并位于无序列表元素上。 |
| 12 | **MDL-菜单--右下角**菜单位于按钮下方，与按钮右边缘对齐，可选，并位于无序列表元素上。 |

## 例子

以下示例将帮助您了解如何使用**mdl-spinner**类来显示不同类型的微调器。

### mdl_menu.htm

[*现场演示*](http://tpcg.io/TQkk1m) *```
<html>
   <head>
      <script 
         src = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.min.js">
      </script>
      <link rel = "stylesheet" 
         href = "https://storage.googleapis.com/code.getmdl.io/1.0.6/material.indigo-pink.min.css">
      <link rel = "stylesheet" 
         href = "https://fonts.googleapis.com/icon?family=Material+Icons">	  

      <style>
         .container {
            position: relative;
            width: 200px;
         }

         .background {
            background: white;
            height: 148px;
            width: 100%;
         }

         .bar {
            box-sizing: border-box;
            background: #BBBBBB;
            color: white;
            width: 100%;
            height: 64px;
            padding: 16px;
         }

         .wrapper {
            box-sizing: border-box;
            position: absolute;
            right: 16px;
         }
      </style>
   </head>

   <body>
      <table>
         <tr><td>Lower Left Menu</td><td>Lower Right Menu</td><td>Top Left Menu</td>
            <td>Top Right Menu</td></tr>
         <tr>
            <td>
               <div class = "container mdl-shadow--2dp">
                  <div class = "bar">    
                     <button id = "demo_menu-lower-left" 
                        class = "mdl-button mdl-js-button mdl-button--icon" 
                        data-upgraded = ",MaterialButton">
                        <i class = "material-icons">more_vert</i>
                     </button>
                     <ul class = "mdl-menu mdl-menu--bottom-left mdl-js-menu mdl-js-ripple-effect"
                        for = "demo_menu-lower-left">
                        <li class = "mdl-menu__item">Item #1</li>
                        <li class = "mdl-menu__item">Item #2</li>
                        <li disabled class = "mdl-menu__item">Disabled Item</li>     
                     </ul>        
                  </div>
                  <div class = "background"></div>
               </div>
            </td>

            <td>
               <div class = "container mdl-shadow--2dp">
                  <div class = "bar">
                     <div class = "wrapper">     
                        <button id = "demo_menu-lower-right" 
                           class = "mdl-button mdl-js-button mdl-button--icon" 
                           data-upgraded = ",MaterialButton">
                           <i class = "material-icons">more_vert</i>
                        </button>
                        <ul class = "mdl-menu mdl-menu--bottom-right mdl-js-menu mdl-js-ripple-effect"
                           for = "demo_menu-lower-right">
                           <li class = "mdl-menu__item">Item #1</li>
                           <li class = "mdl-menu__item">Item #2</li>
                           <li disabled class = "mdl-menu__item">Disabled Item</li>     
                        </ul>
                     </div>
                  </div>
                  <div class = "background"></div>
               </div>
            </td>

            <td>
               <div class = "container mdl-shadow--2dp">
                  <div class = "background"></div>
                  <div class = "bar">    
                     <button id = "demo_menu-top-left" 
                        class = "mdl-button mdl-js-button mdl-button--icon" 
                        data-upgraded = ",MaterialButton">
                        <i class = "material-icons">more_vert</i>
                     </button>
                     <ul class = "mdl-menu mdl-menu--top-left mdl-js-menu mdl-js-ripple-effect"
                        for = "demo_menu-top-left">
                        <li class = "mdl-menu__item">Item #1</li>
                        <li class = "mdl-menu__item">Item #2</li>
                        <li disabled class = "mdl-menu__item">Disabled Item</li>     
                     </ul>        
                  </div>         
               </div>
            </td>

            <td>     
               <div class = "container mdl-shadow--2dp">
                  <div class = "background"></div>
                  <div class = "bar">
                     <div class = "wrapper">     
                        <button id = "demo_menu-top-right" 
                           class = "mdl-button mdl-js-button mdl-button--icon" 
                           data-upgraded = ",MaterialButton">
                           <i class = "material-icons">more_vert</i>
                        </button>
                        <ul class = "mdl-menu mdl-menu--top-right mdl-js-menu mdl-js-ripple-effect"
                           for = "demo_menu-top-right">
                           <li class = "mdl-menu__item">Item #1</li>
                           <li class = "mdl-menu__item">Item #2</li>
                           <li disabled class = "mdl-menu__item">Disabled Item</li>
                        </ul>
                     </div>
                  </div>
               </div>
            </td>

         </tr>
      </table>
   </body>
</html>

```

## 结果

验证结果。

[/materialdesignlite/src/mdl_menu.htm](/materialdesignlite/src/mdl_menu.htm)*