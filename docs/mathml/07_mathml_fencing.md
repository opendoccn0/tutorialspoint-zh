# MathML - 击剑

* * *

<mfenced> 标签是使用大括号、方括号和括号等屏蔽运算符的便捷方法，而不是使用 <mo> 标签。

## 句法

这是使用此标签的简单语法 -

```
<mfenced> expression </mfenced>

```

## 参数

这是该标签所有参数的描述 -

*   **表达式**- 表达式。

## 属性

这是该标签所有属性的描述 -

*   **open** - 指定开始分隔符。默认为“(”。

*   **close** - 指定结束分隔符。默认为“)”。

*   **分隔符**- 指定零个或多个分隔符字符的序列，可以选择用空格分隔。默认为“,”。

## 例子

### 示例 1：没有 <mfenced> 标签

[*现场演示*](http://tpcg.io/c0OpOO) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
   </mrow>
</math>

```

### 输出

<mrow><mo>（</mo> <mi>X</mi> <mo>）</mo></mrow>

### 示例 2：使用 <mfenced> 标签

[*现场演示*](http://tpcg.io/7NfsJY) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mfenced>
      <mi>x</mi>
   </mfenced>
</math>

```

### 输出

<mfenced><mi>X</mi></mfenced>

### 示例 3：f(x,y)

[*现场演示*](http://tpcg.io/diue2Z) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <mi> f </mi>
      <mo> ⁡</mo>
      <mfenced>
         <mi> x </mi>
         <mi> y </mi>
      </mfenced>
   </mrow>
</math>

```

### 输出

<mrow><mi>F</mi> <mo>⁡</mo> <mfenced><mi>X</mi> <mi>y</mi></mfenced></mrow>

### 示例 4：（a+b）

[*现场演示*](http://tpcg.io/bwbNPf) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mfenced>
      <mrow>
         <mi> a </mi>
         <mo> + </mo>
         <mi> b </mi>
      </mrow>
   </mfenced>
</math>

```

### 输出

<mfenced><mrow><mi>A</mi> <mo>+</mo> <mi>乙</mi></mrow></mfenced>

### 示例 5：[0,1)

[*现场演示*](http://tpcg.io/i0dZza) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mfenced open="[">
      <mn> 0 </mn>
      <mn> 1 </mn>
   </mfenced>
</math>

```

### 输出

<mfenced open="["><mn>0</mn> <mn>1</mn></mfenced>*****