# LESS - 命名空间和访问器

## 描述

命名空间用于将 mixin 分组到一个通用名称下。使用命名空间，您可以避免名称冲突，并从外部封装一组 mixin。

## 例子

以下示例演示了 LESS 文件中命名空间和访问器的使用 -

```html
<html>
   <head>
      <title>Less Namespaces and Accessors</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Namespaces and Accessors</h1>
      <p class = "myclass">LESS enables customizable, 
      manageable and reusable style sheet for web site.</p>
   </body>
</html>
```

现在创建`style.less`文件。

### 无风格

```less
.class1 {
   .class2 {
      .val(@param) {
         font-size: @param;
         color:green;
      }
   }
}

.myclass {
   .class1 > .class2 > .val(20px);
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

*   将以上 html 代码保存在`namespaces_accessors.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![范围较小](img/096da4bb5c4b99ee4474867cbbb24109.png)