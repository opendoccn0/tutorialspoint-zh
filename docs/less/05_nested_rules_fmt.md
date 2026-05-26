# LESS - 嵌套规则

## 描述

它是一组 CSS 属性，允许在另一个类中使用一个类的属性，并包含类名作为其属性。在 LESS 中，您可以使用 `class` 或 `id` 选择器以与 CSS 样式相同的方式声明 `mixin`。它可以存储多个值，并且可以在需要时在代码中重用。

## 例子

以下示例演示了 LESS 文件中嵌套规则的使用 -

```html
<html>
   <head>
      <title>Nested Rules</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <div class = "container">
         <h1>First Heading</h1>
         <p>LESS is a dynamic style sheet language that extends the capability of CSS.</p>
         <div class = "myclass">
            <h1>Second Heading</h1>
            <p>LESS enables customizable, manageable and reusable style sheet for web site.</p>
         </div>
      </div>
   </body>
</html>
```

接下来，创建`style.less`文件。

### 无风格

```less
.container {
   h1 {
      font-size: 25px;
      color:#E45456;
   }
   p {
      font-size: 25px;
      color:#3C7949;
   }

   .myclass {
      h1 {
         font-size: 25px;
         color:#E45456;
      }
      p {
         font-size: 25px;
         color:#3C7949;
      }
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
.container h1 {
   font-size: 25px;
   color: #E45456;
}

.container p {
   font-size: 25px;
   color: #3C7949;
}

.container .myclass h1 {
   font-size: 25px;
   color: #E45456;
}

.container .myclass p {
   font-size: 25px;
   color: #3C7949;
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`nested_rules.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![更少的嵌套规则](img/9ff6fdef0b610e2938265e4912a927fd.png)