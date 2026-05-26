# MathML - 根式

`msqrt` 和 `mroot` 元素构造部首。`msqrt` 元素构造平方根，而 `mroot` 元素构造带索引的根式，例如立方根。

## `<msqrt>` 元素

`<msqrt>` 标签用于计算平方根。

### 句法

这是使用此标签的简单语法 -

```
<msqrt> base </msqrt>
```

### 参数

这是该标签所有参数的描述 -

*   `base` - 要绘制平方根的基表达式。

### 属性

这是该标签所有属性的描述 -

*   `mathbackground` - 指定背景颜色。有效格式为 `#rgb`、`#rrggbb` 和 `html` 颜色名称。
*   `mathcolor` - 指定文本颜色。有效格式为 `#rgb`、`#rrggbb` 和 `html` 颜色名称。

### 例子

我们来画一个平方根。

[现场演示](http://tpcg.io/G9SSjQ)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <msqrt>  
      <mn>4</mn>  
   </msqrt>
</math>
```

### 输出

`<msqrt><mn>4</mn></msqrt>`

## `<mroot>` 元素

`<mroot>` 标签用于绘制带有索引的部首。

### 句法

这是使用此标签的简单语法 -

```
<mroot> base index </mroot>
```

### 参数

这是该标签所有参数的描述 -

*   `base` - 要绘制平方根的基表达式。
*   `index` - 要绘制的根的索引。

### 属性

这是该标签所有属性的描述 -

*   `mathbackground` - 指定背景颜色。有效格式为 `#rgb`、`#rrggbb` 和 `html` 颜色名称。
*   `mathcolor` - 指定文本颜色。有效格式为 `#rgb`、`#rrggbb` 和 `html` 颜色名称。

### 例子

我们来画一个立方根。

[现场演示](http://tpcg.io/1ovCBv)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mroot>  
      <mn>8</mn>  
      <mn>3</mn>  
   </mroot>
</math>
```

### 输出

`<mroot><mn>8</mn> <mn>3</mn></mroot>`