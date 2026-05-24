# MathML - 分数

* * *

<mfrac> 标签用于绘制分数。

## 句法

这是使用此标签的简单语法 -

```
<mfrac> numerator denominator </mfrac>

```

## 参数

这是该标签所有参数的描述 -

*   **分子**- 分数的分子。

*   **分母**- 分数的分母。

## 属性

这是该标签所有属性的描述 -

*   **linethickness** - 指定分数条的笔画宽度。值以 px、pt、em 等为单位进行测量。

*   **numalign** - 指定分子的对齐方式。值是左、右或中心。

*   **denomalign** - 指定分母的对齐方式。值是左、右或中心。

*   **bevelled** - 指定分数是垂直显示还是内嵌显示。值是 true 或 false。

## 例子

让我们画一个简单的分数 1/x。

[*现场演示*](http://tpcg.io/vNpTLS) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mfrac>
      <mn>1</mn>
      <mi>x</mi>
   </mfrac>
</math>

```

## 输出

<mfrac><mn>1</mn> <mi>X</mi></mfrac>

让我们构建一个复数分数。

[*现场演示*](http://tpcg.io/tHdTfL) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mfrac linethickness = '3px'>
      <mfrac bevelled = 'true'>
         <mn>1</mn>
         <mi>x</mi>
      </mfrac>

      <mrow>
         <mi>y</mi>
         <mo>-</mo>
         <mn>2</mn>
      </mrow>
   </mfrac>
</math>

```

## 输出

<mfrac linethickness="3px"><mfrac bevelled="true"><mn>1</mn> <mi>X</mi></mfrac> <mrow><mi>y</mi> <mo>-</mo> <mn>2</mn></mrow></mfrac>**