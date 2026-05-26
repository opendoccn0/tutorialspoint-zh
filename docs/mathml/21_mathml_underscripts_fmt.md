# MathML - 下标

* * *

`<munder>` 标签用于绘制下标。它在表达式下添加重音或限制。

## 句法

这是使用此标签的简单语法 -

```
<munder> base underscript </munder>
```

## 参数

这是该标签所有参数的描述 -

*   `base` - 要绘制下标的基本表达式。
*   `下标` - 下标。

## 属性

这是该标签所有属性的描述 -

*   `accentunder` - 如果为 `true`，则下标是重音，并且更接近基本表达式。如果为 `false`，则下标是对基本表达式的限制。默认为 `false`。
*   `align` - 指定下标的对齐方式。有效值为：`left`、`center`、`right`。
*   `class`, `id`, `style` - 与样式表一起使用。
*   `href` - 指向指定 `uri` 的超链接。
*   `mathbackground` - 指定背景颜色。有效格式为 `#rgb`、`#rrggbb` 和 `html` 颜色名称。
*   `mathcolor` - 指定文本颜色。有效格式为 `#rgb`、`#rrggbb` 和 `html` 颜色名称。

## 例子

我们来画一个下标。

[现场演示](http://tpcg.io/btEK3J)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <munder accent="true">    
     <mrow>    
       <mi> x </mi>    
       <mo> + </mo>    
       <mi> y </mi>    
       <mo> + </mo>    
       <mi> z </mi>    
     </mrow>    
     <mo>&#x23F;</mo>    
   </munder>
</math>
```

## 输出

```
<munder accent="true"><mrow><mi>X</mi> <mo>+</mo> <mi>y</mi> <mo>+</mo> <mi>z</mi></mrow> <mo>ſ</mo></munder>
```