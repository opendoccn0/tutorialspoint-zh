# LESS - Mixin 守卫

## 描述

如果您想匹配表达式上的简单值或参数数量，那么您可以使用守卫。它与 mixin 声明相关联，并包含附加到 mixin 的条件。每个 mixin 都会有一个或多个以逗号分隔的守卫；守卫必须括在括号内。LESS 使用受保护的 mixin 而不是`if/else`语句，并执行计算来指定匹配的 mixin。

下表描述了不同类型的 mixins 防护以及说明。

| 先生。 | 类型和描述 |
| --- | --- |
| 1 | [防护比较运算符](/less/guard_comparison_operators.htm)您可以使用比较运算符 (`=`) 来比较数字、字符串、标识符等。 |
| 2 | [保护逻辑运算符](/less/guard_logical_operators.htm)您可以使用`and`关键字来解决带有防护的逻辑运算符。 |
| 3 | [类型检查功能](/less/type_checking_functions.htm)它包含用于确定匹配 mixin 的值类型的内置函数。 |
| 4 | [条件混合](/less/conditional_mixins.htm)LESS 使用`默认`函数将 mixin 与其他混合匹配进行匹配。 |

## 例子

以下示例演示了在 LESS 文件中使用 mixin 防护 -

```html
<!doctype html>
   <head>
      <title>Mixin Guards</title>
      <link rel = "stylesheet" href = "style.css" type = "text/css" />
   </head>

   <body>
      <h2>Example of Mixin Guards</h2>
      <p class = "class1">Hello World...</p>
      <p class = "class2">Welcome to Tutorialspoint...</p>
   </body>
</html>
```

现在，创建`style.less`文件。

### 无风格

```less
.mixin (@a) when (lightness(@a) >= 50%) {
   font-size: 14px;
}

.mixin (@a) when (lightness(@a) < 50%) {
   font-size: 16px;
}

.mixin (@a) {
   color: @a;
}

.class1 {
   .mixin(#FF0000)
}

.class2 {
   .mixin(#555)
}
```

您可以使用以下命令将`style.less`编译为`style.css` -

```bash
lessc style.less style.css
```

执行上述命令；它将使用以下代码自动创建`style.css`文件 -

### 样式.css

```css
.class1 {
   font-size: 14px;
   color: #FF0000;
}

.class2 {
   font-size: 16px;
   color: #555;
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`mixin-guard.html`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![混合卫士](img/c87154209fe3838069a3343ffef314a1.png)