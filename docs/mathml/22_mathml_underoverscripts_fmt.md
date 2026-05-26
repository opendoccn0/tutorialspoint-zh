# MathML - 下标-上标

`<munderover>` 标签用于在下标上方和下方绘制。它在表达式之上和之下添加重音或限制。

## 句法

这是使用此标签的简单语法 -

```
<munderover> base underscript overscript </munderover>
```

## 参数

这是该标签所有参数的描述 -

*   `base` - 要绘制下标的基本表达式。
*   `underscript` - 下标。
*   `overscript` - 上标。

## 属性

这是该标签所有属性的描述 -

*   `accent` - 如果为 `true`，则上方脚本是重音，并且更接近基本表达式。如果为 `false`，则覆盖脚本是对基本表达式的限制。默认为 `false`。
*   `accentunder` - 如果为 `true`，则下标是重音，并且更接近基本表达式。如果为 `false`，则下标是对基本表达式的限制。默认为 `false`。
*   `align` - 指定下标的对齐方式。有效值为：`left`、`center`、`right`。默认为 `center`。

## 例子

我们来画一个下标。

[现场演示](http://tpcg.io/4XHROA)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <munderover>
         <mo> &#x222B;</mo>
         <mn> 0 </mn>
         <mi> &#x221E;</mi>
      </munderover>
   </mrow>
</math>
```

## 输出

<mrow><munderover><mo>∫</mo> <mn>0</mn> <mi>无穷大</mi></munderover></mrow>