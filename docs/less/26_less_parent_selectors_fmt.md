# LESS - 父选择器

在本章中，让我们了解`父选择器`是如何工作的。可以使用`&`（与号）运算符来引用父选择器。`嵌套规则的父选择器由&`运算符表示，在将修改类或伪类应用于现有选择器时使用。

下表显示了父选择器的类型 -

| 编号 | 类型和描述 |
| --- | --- |
| 1 | [`多重 &`](/less/multiple.htm) `&`将代表最近的选择器以及所有父选择器。 |
| 2 | [`更改选择器顺序`](/less/changing_selector_order.htm) 当选择器顺序更改时，将选择器添加到继承（父）选择器之前非常有用。 |
| 3 | [`组合爆炸`](/less/combinatorial_explosion.htm) `&`还可以在以逗号分隔的列表中生成选择器的所有可能排列。 |

## 例子

以下示例演示了 LESS 文件中父选择器的使用 -

```html
<!doctype html>
   <head>
      <link rel = "stylesheet" href = "style.css" type = "text/css" />
      <title>Parent Selector</title>
   </head>

   <body>
      <h2>Welcome to TutorialsPoint</h2>
      <ul>
         <li><a>SASS</a></li>
         <li><a>LESS</a></li>
      </ul>
   </body>
</html>
```

接下来，创建`style.less`文件。

### 无风格

```less
a {
   color: #5882FA;
   &:hover {
      background-color: #A9F5F2;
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
a {
   color: #5882FA;
}

a:hover {
   background-color: red;
}
```

在上面的示例中，`&`指的是选择器`a`。

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`parent_selector1.htm`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![少父选择器](img/6fe3fce14f19bc75733a3c0a63279294.png)

`父选择器`运算符有很多用途，例如，当您需要以默认方式以外的其他方式组合嵌套规则的选择器时。`&`的另一个典型用途是重复生成类名。欲了解更多信息，[请点击此处](/less/parent_selector2.htm)。