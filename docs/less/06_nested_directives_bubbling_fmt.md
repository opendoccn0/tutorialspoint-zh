# LESS - 嵌套指令和冒泡

## 描述

您可以以与嵌套选择器相同的方式嵌套`媒体`和`关键帧`等指令。您可以将该指令放在顶部，并且其相关元素在其规则集中不会更改。这称为`冒泡`过程。

## 例子

以下示例演示了 LESS 文件中嵌套指令和冒泡的使用 -

```html
<html>
   <head>
      <title>Nested Directives</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Nested Directives</h1>
      <p class = "myclass">LESS enables customizable, 
      manageable and reusable style sheet for web site.</p>
   </body>
</html>
```

接下来，创建文件`style.less`。

### 无风格

```less
.myclass {
   @media screen {
      color: blue;
      @media (min-width: 1024px) {
         color: green;
      }
   }
   @media mytext {
      color: black;
   }
}
```

您可以使用以下命令将`style.less`文件编译为`style.css` -

```bash
lessc style.less style.css
```

执行上述命令；它将使用以下代码自动创建`style.css`文件 -

### 样式.css

```css
@media screen {
   .myclass {
      color: blue;
   }
}
@media screen and (min-width: 1024px) {
   .myclass {
      color: green;
   }
}
@media mytext {
   .myclass {
      color: black;
   }
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`nested_directives_bubbling.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![较少嵌套指令](img/f21bbda8d1cc647c028974aba8dd6bff.png)