# MathML - 重复小数

具有无限重复数字的十进制数（例如 1/3 (.3333...)）通过在重复数字上方或下方放置一条水平线来表示。`<mstack>`、`<msrow>` 和 `<msline>` 元素可用于创建具有重复数字的十进制数字，如下所示。

## 例子

### 实施例1

[现场演示](http://tpcg.io/1U52wP)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mstack stackalign = "right">
      <msline length = "1"/>
      <mn> 0.3333 </mn>
   </mstack>
</math>
```

### 输出

```
<mstack stackalign="right"><mn>0.3333</mn></mstack>
```

### 实施例2

[现场演示](http://tpcg.io/TnW9DL)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mstack stackalign="right">
      <msline length="6"/>
      <mn> 0.142857 </mn>
   </mstack>
</math>
```

### 输出

```
<mstack stackalign="right"><mn>0.142857</mn></mstack>
```

### 实施例3

[现场演示](http://tpcg.io/b8VDmA)

```
<math xmlns = "http://www.w3.org/1998/Math/MathML">
   <mstack stackalign="right">   
      <mn> 0.142857 </mn>
      <msline length="6"/>
   </mstack>
</math>
```

### 输出

```
<mstack stackalign="right"><mn>0.142857</mn></mstack>
```