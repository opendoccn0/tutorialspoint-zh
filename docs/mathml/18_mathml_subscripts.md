# MathML - 下标

* * *

<msub> 标签用于绘制表达式的下标。

## 句法

这是使用此标签的简单语法 -

```
<msub> base subscript </msub>

```

## 参数

这是该标签所有参数的描述 -

*   **base** - 要绘制下标的基本表达式。

*   **下标**- 下标。

## 属性

这是该标签所有属性的描述 -

*   **subscriptshift** - 指定将下标移动到表达式基线下方的最小空间。

*   **class, id, style** - 与样式表一起使用。

*   **href** - 指定指向指定 uri 的超链接。

*   **mathbackground** - 指定背景颜色。有效格式为 #rgb、#rrggbb 和 html 颜色名称。

*   **mathcolor** - 指定文本颜色。有效格式为 #rgb、#rrggbb 和 html 颜色名称。

## 例子

我们来画一个下标。

[*现场演示*](http://tpcg.io/VnNqLe) *```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <msub>  
      <mi>x</mi>  
      <mn>1</mn>  
   </msub>
</math> 

```

## 输出

<msub><mi>X</mi> <mn>1</mn></msub>*