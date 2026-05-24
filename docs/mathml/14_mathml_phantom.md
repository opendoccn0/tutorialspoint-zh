# MathML - 幻影

* * *

<mphantom> 元素以不可见方式呈现，保持相同的大小和其他尺寸（包括基线位置），就像其内容正常呈现时一样。它用于通过不可见的重复子表达式来对齐表达式的各个部分。

## 句法

这是使用此标签的简单语法 -

```
<mphantom> expression </mphantom>

```

## 参数

这是该标签所有参数的描述 -

*   **表达式**- 推断多个子项的 mrow。

## 属性

这是该标签所有属性的描述 -

*   **mathbackground** - 指定背景颜色。有效格式为 #rgb、#rrggbb 和 html 颜色名称。

## 例子

[*现场演示*](http://tpcg.io/KivlD1) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mfrac>
      <mrow>
         <mi> x </mi>
         <mo> + </mo>
         <mi> y </mi>
         <mo> + </mo>
         <mi> z </mi>
      </mrow>

      <mrow>
         <mi> x </mi>
         <mphantom>
            <mo> + </mo>
         </mphantom>

         <mphantom>
            <mi> y </mi>
         </mphantom>
         <mo> + </mo>
         <mi> z </mi>
      </mrow>
   </mfrac>
</math>  

```

## 输出

<mfrac><mrow><mi>X</mi> <mo>+</mo> <mi>y</mi> <mo>+</mo> <mi>z</mi></mrow> <mrow><mi>X</mi> <mphantom><mo>+</mo></mphantom> <mphantom><mi>y</mi></mphantom> <mo>+</mo> <mi>z</mi></mrow></mfrac>*