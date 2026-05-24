# MathML - 上标

* * *

<msup> 标签用于将上标绘制到表达式中。

### 句法

这是使用此标签的简单语法 -

```
<msup> base superscript </msup>

```

### 参数

这是该标签所有参数的描述 -

*   **base** - 要绘制上标的基本表达式。

*   **上标**- 上标。

### 属性

这是该标签所有属性的描述 -

*   **superscriptshift** - 指定将上标移动到表达式基线上方的最小空间。

*   **class, id, style** - 与样式表一起使用。

*   **href** - 指定指向指定 uri 的超链接。

*   **mathbackground** - 指定背景颜色。有效格式为 #rgb、#rrggbb 和 html 颜色名称。

*   **mathcolor** - 指定文本颜色。有效格式为 #rgb、#rrggbb 和 html 颜色名称。

### 例子

我们来画一个上标。

[*现场演示*](http://tpcg.io/bSKhVb) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <msup>  
      <mi>x</mi>  
      <mn>1</mn>  
   </msup>
</math> 

```

### 输出

<msup><mi>X</mi> <mn>1</mn></msup>

## 对子表达式进行分组

使用 mrow 可以在上标中添加子表达式。

[*现场演示*](http://tpcg.io/6EnXhQ) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <msup>  
      <mi>e</mi>  
      <mrow>  
         <mn>2</mn>  
         <mi>x</mi>  
         <mo>+</mo>  
         <mn>1</mn>  
      </mrow>   
   </msup>
</math>   

```

### 输出

<msup><mi>e</mi> <mrow><mn>2</mn> <mi>X</mi> <mo>+</mo> <mn>1</mn></mrow></msup>**