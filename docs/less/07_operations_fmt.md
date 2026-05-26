# LESS - 运营

## 描述

LESS 支持一些算术运算，例如加 (`+`)、减 (`-`)、乘 (`*`) 和除 (`/`)，它们可以对任何数字、颜色或变量进行运算。当您使用变量并且您喜欢进行简单的数学运算时，运算可以节省大量时间。

## 例子

以下示例演示了 LESS 文件中操作的使用 -

```html
<html>
   <head>
      <title>Less Operations</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Operations</h1>
      <p class = "myclass">LESS enables customizable, 
      manageable and reusable style sheet for web site.</p>
   </body>
</html>
```

接下来，创建文件`style.less`。

### 无风格

```less
@fontSize: 10px;
.myclass {
   font-size: @fontSize * 2;
   color:green;
}
```

您可以使用以下命令将`style.less`文件编译为`style.css` -

```bash
lessc style.less style.css
```

执行上述命令；它将使用以下代码自动创建`style.css`文件 -

### 样式.css

```css
.myclass {
   font-size: 20px;
   color: green;
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`Operations.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![减少操作](img/fe373c83508d5a6719f949daed84de04.png)