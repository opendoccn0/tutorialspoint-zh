# MathML - 上标

`<mover>`标签用于绘制上标。它在表达式上添加重音或限制。

## 句法

这是使用此标签的简单语法：

```
<mover> base overscript </mover>
```

## 参数

这是该标签所有参数的描述：

*   `base` - 要在其上绘制上标的基本表达式。
*   `overscript` - 上标。

## 属性

这是该标签所有属性的描述：

*   `accent` - 如果为 `true`，则上方脚本是重音，并且更接近基本表达式。如果为 `false`，则覆盖脚本是对基本表达式的限制。默认为 `false`。
*   `align` - 指定上方脚本的对齐方式。有效值为：`left`、`center`、`right`。
*   `class`, `id`, `style` - 与样式表一起使用。
*   `href` - 指向指定 `uri` 的超链接。
*   `mathbackground` - 指定背景颜色。有效格式为 `#rgb`、`#rrggbb` 和 HTML 颜色名称。
*   `mathcolor` - 指定文本颜色。有效格式为 `#rgb`、`#rrggbb` 和 HTML 颜色名称。

## 例子

我们来画一个上标吧。

[现场演示](http://tpcg.io/m9BcT4)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mover accent = "true">    
     <mrow>    
       <mi> x </mi>    
       <mo> + </mo>    
       <mi> y </mi>    
       <mo> + </mo>    
       <mi> z </mi>    
     </mrow>    
     <mo>&#x23DE;</mo>    
   </mover>
</math>
```

## 输出

```
<mover accent="true"><mrow><mi>X</mi> <mo>+</mo> <mi>y</mi> <mo>+</mo> <mi>z</mi></mrow> <mo>⏞</mo></mover>
```