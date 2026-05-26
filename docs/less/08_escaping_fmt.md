# LESS - 逃避

## 描述

它动态构建选择器并使用属性或变量值作为任意字符串。

## 例子

以下示例演示了 LESS 文件中转义的使用 -

```html
<html>
   <head>
      <title>Less Escaping</title>
      <link rel = "stylesheet" type = "text/css" href = "style.css" />
   </head>

   <body>
      <h1>Example using Escaping</h1>
      <p>LESS enables customizable, manageable and reusable style sheet for web site.</p>
   </body>
</html>
```

现在创建`style.less`文件。

### 无风格

```css
p {
   color: ~"green";
}
```

您可以使用以下命令将`style.less`文件编译为`style.css` -

```bash
lessc style.less style.css
```

执行上面的命令，它将自动创建 `style.css` 文件，代码如下 -

### 样式.css

```css
p {
   color: green;
}
```

将 LESS 代码编译为 CSS 代码后，`~"some_text"`中写入的任何内容都将显示为`some_text`。

## 输出

现在让我们执行以下步骤来看看上面的代码是如何工作的 -

*   将以上 html 代码保存在`escaping.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![少逃避](img/109e6349a9183fda652aab02c8425d84.png)