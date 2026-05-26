# MathML - 进位

`<mscarries>` 元素可用于创建初等数学中出现的进位、借位和划掉。`<mscarries>` 的子级与 `<mstack>` 的下一行中的元素相关联。`<mscarries>` 的每个子级（`<mscarry>` 或 `<none/>` 除外）均被视为被 `<mscarry>` 隐式包围。当特定列不需要进位时使用 `<none/>`。`<mscarries>` 元素将 `displaystyle` 设置为 `false`，并将 `scriptlevel` 加 1，因此子项通常以较小的字体显示。

## 句法

这是使用此标签的简单语法 -

```
<mscarries> expression <mscarry> <none/> </mscarry> </mscarries>
```

## 参数

这是该标签所有参数的描述 -

*   `表达式` - 要应用进位/借位的表达式。
*   `mscarry` - 携带标签。

## 属性

这是该标签所有属性的描述 -

*   `position` - 指定该组中行相对于包含的 `msgroup` 确定的位置的水平位置。
*   `location` - 指定进位或借位相对于相关列中其下方字符的位置。值为 `w`、`nw`、`n`、`ne`、`e`、`se`、`s`、`sw`。
*   `crossout` - 指定如何划掉每个进位下面的列内容；可以给出一个或多个值并且绘制所有值。值为 `none`、`updiagonalstrike`、`downdiagonalstrike`、`verticalstrike`、`horizontalstrike`。默认为 `none`。
*   `scriptsizemultiplier` - 指定更改字体大小的因子。

## 例子

[现场演示](http://tpcg.io/DSpYDD)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mstack>
      <mscarries crossout='updiagonalstrike'>
         <mn>2</mn>
         <mn>12</mn>  
         <mscarry crossout='none'>
            <none/> 
         </mscarry>
      </mscarries>
      <mn>2,327</mn>

      <msrow>
         <mo>-</mo> 
         <mn> 1,156</mn> 
      </msrow>
      <msline/>
      <mn>1,171</mn>
   </mstack>
</math>
```

## 输出

<mstack><mscarries crossout="updiagonalstrike"><mn>2</mn> <mn>12</mn></mscarries> <mn>2,327</mn> <msrow><mo>-</mo> <mn>1,156</mn></msrow> <mn>1,171</mn></mstack>