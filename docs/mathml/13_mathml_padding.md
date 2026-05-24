# MathML - 填充

* * *

<mpadded> 元素用于在其内容周围添加填充或额外空间。它可用于调整大小和定位，例如负填充，这可能会导致 mplated 的内容与相邻内容的渲染重叠。

## 句法

这是使用此标签的简单语法 -

```
<mpadded> expression </mpadded>

```

## 参数

这是该标签所有参数的描述 -

*   **表达式**- 推断多个子项的 mrow。

## 属性

这是该标签所有属性的描述 -

*   **height** - 设置或增加 mppped 元素的高度。

*   **深度**- 设置或增加 mppped 元素的深度。

*   **width** - 设置或增加 mppped 元素的宽度。

*   **lspace** - 设置子内容的水平空间。

*   **voffset** - 设置子内容的垂直空间。

## 例子

### 实施例1

[*现场演示*](http://tpcg.io/rB8Viw) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <mi>x</mi>
      <mpadded lspace = "0.2em" voffset = "0.3ex">
         <mi>y</mi>
      </mpadded>
      <mi>z</mi>
   </mrow>
</math>

```

### 输出

<mrow><mi>X</mi> <mpadded lspace="0.2em" voffset="0.3ex"><mi>y</mi></mpadded> <mi>z</mi></mrow>

### 实施例2

[*现场演示*](http://tpcg.io/a5mtul) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <mi>x</mi>
      <mpadded width = "+90%width" height = "+0.3ex" depth = "+0.3ex">
         <mi>y</mi>
      </mpadded>
      <mi>z</mi>
   </mrow>
</math>

```

### 输出

<mrow><mi>X</mi> <mpadded width="+90%width" height="+0.3ex" depth="+0.3ex"><mi>y</mi></mpadded> <mi>z</mi></mrow>

### 实施例3

[*现场演示*](http://tpcg.io/XCwTkH) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <mi>x</mi>
      <mpadded lspace = "0.3em" width = "+0.6em">
         <mi>y</mi>
      </mpadded>
      <mi>z</mi>
   </mrow>
</math>

```

### 输出

<mrow><mi>X</mi> <mpadded lspace="0.3em" width="+0.6em"><mi>y</mi></mpadded> <mi>z</mi></mrow>***