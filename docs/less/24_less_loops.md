# LESS - 循环

* * *

在本章中，我们将了解循环在 LESS 中是如何工作的。循环语句允许我们多次执行一条语句或一组语句。当递归 mixin 与**Guard Expressions**和**Pattern Matching**结合时，可以创建各种迭代/循环结构。

## 例子

以下示例演示了 LESS 文件中循环的使用 -

### 循环示例.htm

```
<!doctype html>
   <head>
      <link rel = "stylesheet" href = "style.css" type = "text/css" />
   </head>

   <body>
      <div class = "cont">
         <h2>Welcome to TutorialsPoint</h2>
         <p>The largest Tutorials Library on the web. </p>
      </div>
   </body>
</html>

```

接下来，创建*style.less*文件。

### 无风格

```
.cont(@count) when (@count > 0) {
   .cont((@count - 1));
   width: (25px * @count);
}

div {
   .cont(7);
}

```

您可以使用以下命令将*style.less*文件编译为*style.css -*

```
lessc style.less style.css

```

执行上述命令；它将使用以下代码自动创建*style.css文件 -*

### 样式.css

```
div {
   width: 25px;
   width: 50px;
   width: 75px;
   width: 100px;
   width: 125px;
   width: 150px;
   width: 175px;
}

```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在**loop_example.htm**文件中。

*   在浏览器中打开此 HTML 文件，将显示以下输出。

![减少 CSS 保护](img/689e4ce028fd4d2ec01074f815ad1c6d.png)