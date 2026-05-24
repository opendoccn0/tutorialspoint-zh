# MathML - 乘法

* * *

<msgroup> 用于对 <mstack> 元素和 <mlongdiv> 元素内的行进行分组，以具有相对于堆栈对齐的位置。具有shift属性的<msgroup>元素可用于创建简单的乘法。

## 句法

这是使用此标签的简单语法 -

```
<msgroup> expression </msgroup>

```

## 参数

这是该标签所有参数的描述 -

*   **表达式**- 表达式。

## 属性

这是该标签所有属性的描述 -

*   **position** - 指定组内行相对于包含的 msgroup 控制的位置的水平位置（根据其位置和移位属性）。默认值为 0。

*   **shift** - 指定组内连续子项（行或组）的位置增量移动。默认值为 0。

## 例子

[*现场演示*](http://tpcg.io/6Xd37J) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mstack>
      <msgroup>
         <mn>123</mn>
         <msrow>
            <mo>×</mo>
            <mn>321</mn>
         </msrow>
      </msgroup>
      <msline/>

      <msgroup shift = "1">
         <mn>123</mn>
         <mn>246</mn>
         <mn>369</mn>
      </msgroup>
      <msline/>
      <mn>39483</mn>
   </mstack>
</math>

```

## 输出

<mstack><msgroup><mn>123</mn> <msrow><mo>×</mo> <mn>321</mn></msrow></msgroup> <msgroup shift="1"><mn>123</mn> <mn>246</mn> <mn>第369章</mn></msgroup> <mn>39483</mn></mstack>*