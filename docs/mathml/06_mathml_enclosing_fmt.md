# MathML - 封闭

`<menclose>` 标签用于呈现由其 `notation` 属性指定的封闭符号内的内容。它接受单个参数作为多个子项的推断。

## 句法

这是使用此标签的简单语法 -

```
<menclose> expression </menclose>
```

## 参数

这是该标签所有参数的描述 -

*   `表达式` - 表达式。

## 属性

这是该标签所有属性的描述 -

*   `notation` - 指定用于包围子项的空格分隔的符号列表。有效值为 `longdiv`、`actuarial`、`phasorangle`、`radical`、`box`、`roundedbox`、`circle`、`left`、`right`、`top`、`bottom`、`updiagonalstrike`、`downdiagonalstrike`、`verticalstrike`、`horizontalstrike`、`northarrow`、`madruwb`、`text`。默认为 `longdiv`。

## 例子

[现场演示](http://tpcg.io/jNYbFR)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mi>C</mi>
   <mrow>
      <menclose notation = 'phasorangle'>
         <mrow>
            <mo>−</mo>
            <mfrac>
               <mi>π</mi>
               <mn>2</mn>
            </mfrac>
         </mrow>
      </menclose>
   </mrow>
</math>
```

## 输出

```
<mi>C</mi> <mrow><menclose notation="phasorangle"><mrow><mo>-</mo> <mfrac><mi>π</mi> <mn>2</mn></mfrac></mrow></menclose></mrow>
```