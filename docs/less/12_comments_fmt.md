# LESS - 注释

## 描述

注释使代码对用户来说清晰易懂。你可以在代码中使用块样式和内联注释，但是当你编译LESS代码时，单行注释不会出现在CSS文件中。

## 例子

以下示例演示了 LESS 文件中注释的使用 -

```html
<html>
   <head>
      <title>Less Comments</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Comments</h1>
      <p class = "myclass">LESS enables customizable, 
      manageable and reusable style sheet for web site.</p>
      <p class = "myclass1">It allows reusing CSS code and 
      writing LESS code with same semantics.</p>
   </body>
</html>
```

现在创建`style.less`文件。

### 无样式

```less
/* It displays the
green color! */
.myclass {
   color: green;
}

// It displays the blue color
.myclass1 {
   color: red;
}
```

您可以使用以下命令将`style.less`文件编译为`style.css` -

```bash
lessc style.less style.css
```

现在执行上面的命令；它将使用以下代码自动创建`style.css`文件 -

### 样式.css

```css
/* It displays the
green color! */
.myclass {
   color: green;
}

.myclass1 {
   color: red;
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`comments.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![少评论](img/0d943a031a575d767a550afa5a60fe00.png)