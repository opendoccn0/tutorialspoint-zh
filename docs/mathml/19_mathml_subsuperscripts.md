# MathML - 下标-上标

* * *

<msubsup> 标签用于将下标和上标附加到表达式。

## 句法

这是使用此标签的简单语法 -

```
<msubsup> base subscript superscript</msubsup>

```

## 参数

这是该标签所有参数的描述 -

*   **base** - 要绘制下标和上标的基本表达式。

*   **下标**- 下标。

*   **上标**- 上标。

## 属性

这是该标签所有属性的描述 -

*   **subscriptshift** - 指定将下标移动到表达式基线下方的最小空间。

*   **superscriptshift** - 指定将上标移动到表达式基线上方的最小空间。

## 例子

让我们画一个下标和上标。

[*现场演示*](http://tpcg.io/EPg999) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <msubsup>
         <mo> ∫</mo>
         <mn> 0 </mn>
         <mn> 1 </mn>
      </msubsup>

      <mrow>
         <msup>
            <mi> e</mi>
            <mi> x </mi>
         </msup>
         <mo> ⁢</mo>

         <mrow>
            <mi> d</mi>
            <mi> x </mi>
         </mrow>
      </mrow>
   </mrow>
</math> 

```

## 输出

<mrow><msubsup><mo>∫</mo> <mn>0</mn> <mn>1</mn></msubsup> <mrow><msup><mi>e</mi> <mi>X</mi></msup> <mo>⁢</mo> <mrow><mi>d</mi> <mi>X</mi></mrow></mrow></mrow>*