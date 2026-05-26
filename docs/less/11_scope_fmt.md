# LESS - 范围

## 描述

变量范围指定可用变量的位置。将从本地作用域中搜索变量，如果它们不可用，则编译器将从父作用域中搜索。

## 例子

以下示例演示了 LESS 文件中命名空间和访问器的使用 -

```html
<html>
   <head>
      <title>Less Scope</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Scope</h1>
      <p class = "myclass">LESS enables customizable, 
      manageable and reusable style sheet for web site.</p>
   </body>
</html>
```

现在创建`style.less`文件。

### 无风格

```less
@var: @a;
@a: 15px;

.myclass {
   font-size: @var;
   @a:20px;
   color: green;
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

*   将以上 html 代码保存在`scope.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![范围较小](img/395d95f28e80256b3e4c8864cd5e0c3e.png)