# LESS - 函数

## 描述

LESS 将 JavaScript 代码与值的操作进行映射，并使用预定义的函数来操作样式表中的 HTML 元素方面。它提供了多种操作颜色的函数，例如舍入函数、下取整函数、向上取整函数、百分比函数等。

## 例子

以下示例演示了 LESS 文件中函数的使用 -

```html
<html>
   <head>
      <title>Less Functions</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Functions</h1>
      <p class = "mycolor">LESS enables customizable, 
      manageable and reusable style sheet for web site.</p>
   </body>
</html>
```

现在创建`style.less`文件。

### 无风格

```less
@color: #FF8000;
@width:1.0;
.mycolor {
   color: @color;
   width: percentage(@width);
}
```

您可以使用以下命令将`style.less`文件编译为`style.css` -

```bash
lessc style.less style.css
```

现在执行上面的命令；它将使用以下代码自动创建`style.css`文件 -

### 样式.css

```css
.mycolor {
   color: #FF8000;
   width: 100%;
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`functions.html`文件中。
*   在浏览器中打开此 HTML 文件，您将收到以下输出。

![功能较少](img/8ff5864f2e0465976a20d0428290cd6d.png)