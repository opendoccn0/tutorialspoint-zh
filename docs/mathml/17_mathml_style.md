# MathML - 风格

* * *

<mstyle> 标签用于进行影响其内容呈现的样式更改。

## 句法

这是使用此标签的简单语法 -

```
<mstyle> expression </mstyle>

```

## 参数

这是该标签所有参数的描述 -

*   **表达式**- 推断的 mrow 元素。

## 属性

这是该标签所有属性的描述 -

*   **scriptlevel** - 指定子级的脚本级别。如果没有符号，则将 scriptlevel 设置为指定值；使用符号可增加（“+”）或减少（“-”）当前值。

*   **displaystyle** - 指定显示样式。

*   **scriptsizemultiplier** - 指定由于脚本级别的变化而用于调整字体大小的乘数。

*   **scriptminsize** - 指定由于脚本级别更改而允许的最小字体大小。

*   **infixlinebreakstyle** - 指定用于中缀运算符的默认换行样式。

*   **decimalpoint** - 当“decimalpoint”值用于指定对齐时，指定用于确定 <mstack> 和 <mtable> 列中的对齐点的字符。默认为“.”。

## 例子

### 示例 1：没有 <mstyle> 标签

[*现场演示*](http://tpcg.io/aEgY3A) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mrow>
      <mo maxsize = "100%"> ( </mo>
      <mfrac> 
         <mi> a </mi> 
         <mi> b </mi> 
      </mfrac>
      <mo maxsize = "100%"> ) </mo>
   </mrow>
</math>

```

### 输出

<mrow><mo maxsize="100%">（</mo> <mfrac><mi>A</mi> <mi>乙</mi></mfrac> <mo maxsize="100%">）</mo></mrow>

### 示例 2：使用 <mstyle> 标签

[*现场演示*](http://tpcg.io/7Wovnr) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mstyle maxsize = "100%">
      <mrow>
         <mo> ( </mo>
         <mfrac> 
            <mi> a </mi> 
            <mi> b </mi> 
         </mfrac>
         <mo> ) </mo>
      </mrow>
   </mstyle>
</math>

```

### 输出

<mstyle maxsize="100%"><mrow><mo>（</mo> <mfrac><mi>A</mi> <mi>乙</mi></mfrac> <mo>）</mo></mrow></mstyle>**