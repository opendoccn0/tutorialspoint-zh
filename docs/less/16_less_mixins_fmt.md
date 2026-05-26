# LESS - 混合

---

Mixin 类似于编程语言中的函数。Mixin 是一组 CSS 属性，允许您将一个类的属性用于另一个类，并包含类名作为其属性。在 LESS 中，您可以使用 class 或 id 选择器以与 CSS 样式相同的方式声明 mixin。它可以存储多个值，并且可以在需要时在代码中重用。

下表详细演示了 LESS `mixin` 的使用。

| 序号 | Mixin 的用法和描述 |
| :--- | :--- |
| 1 | [不输出 Mixin](/less/less_mixin_not_outputting.htm) 只需在其后面放置括号即可使 Mixins 在输出中消失。 |
| 2 | [Mixins 中的选择器](/less/less_mixin_selectors.htm) mixin 不仅可以包含属性，还可以包含选择器。 |
| 3 | [命名空间](/less/less_mixin_namespaces.htm) 命名空间用于将 mixin 分组到一个通用名称下。 |
| 4 | [受保护的命名空间](/less/less_mixin_guarded_namespaces.htm) 当 guard 应用于命名空间时，仅当 guard 条件返回 true 时，才会使用它定义的 mixins。 |
| 5 | [`!important` 关键字](/less/less_mixin_important.htm) `!important` 关键字用于覆盖特定属性。 |

## 例子

以下示例演示了 LESS 文件中 `mixin` 的使用：

```html
<html>
   <head>
      <link rel = "stylesheet" href = "style.css" type = "text/css" />
      <title>LESS Mixins</title>
   </head>

   <body>
      <h1>Welcome to Tutorialspoint</h1>
      <p class = "p1">LESS is a CSS pre-processor that enables customizable, 
      manageable and reusable style sheet for web site.</p>
      <p class = "p2">LESS is a dynamic style sheet language that extends the capability of CSS.</p>
      <p class = "p3">LESS is cross browser friendly.</p>
   </body>
</html>
```

接下来，创建 `style.less` 文件。

### 无风格

```less
.p1 {
   color:red;
}

.p2 {
   background : #64d9c0;
   .p1();
}

.p3 {
   background : #LESS520;
  .p1;
}
```

您可以使用以下命令将 `style.less` 编译为 `style.css`：

```bash
lessc style.less style.css
```

执行上述命令；它将使用以下代码自动创建 `style.css` 文件：

### 样式.css

```css
.p1 {
   color: red;
}

.p2 {
   background: #64d9c0;
   color: red;
}

.p3 {
   background: #LESS520;
   color: red;
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的：

*   将以上 html 代码保存在 `less_mixins.html` 文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![更少的混入](img/a3abed17b207db90ca563e070f7d41c2.png)

调用 mixin 时括号是可选的。在上面的例子中，两个语句 `.p1();` 和 `.p1;` 做同样的事。