# W3.CSS - 模态对话框

***

W3.CSS 可用于显示可自定义的模式对话框，而不是标准的 JavaScript 警报。

它使用 `w3-row` 和 `w3-col` 样式类分别定义行和列。

| 先生。没有。 | 类名和描述 |
| :--- | :--- |
| 1 | `模态对话框`代表定义对话框的主父窗口。 |
| 2 | `w3-模态对话框`代表对话框内容容器。 |
| 3 | `w3-模态内容`代表对话框内容。 |

## 例子

### w3css_modal_dialog.htm

[现场演示](http://tpcg.io/YmUZNv)

```html
<html>
   <head>
      <title>The W3.CSS Modal dialog</title>
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "stylesheet" href = "https://www.w3schools.com/lib/w3.css">
   </head>

<body class = "w3-container">
      <h2>Modal dialog Demo</h2>
      <a class = "w3-btn w3-teal" href = "#model-dialog">Open a Modal dialog</a>
      <div id = "model-dialog" class = "w3-modal">
         <div class = "w3-modal-dialog">
            <div class = "w3-modal-content w3-card-8">
               <header class = "w3-container w3-teal">
                  <a href = "#" class = "w3-closebtn">×</a>
                  <h2>TutorialsPoint</h2>
               </header>
               <div class = "w3-container">
                  <p>Hello World!</p>
               </div>
               <footer class = "w3-container w3-teal">
                  <p>@TutorialsPoint.COM</p>
               </footer>
            </div>
         </div>
      </div>
   </body>
</html>
```

## 结果

验证结果。

[/w3css/src/w3css_modal_dialog.htm](/w3css/src/w3css_modal_dialog.htm)