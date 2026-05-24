# 原型 - 表达范围

* * *

原型范围表示值的区间。获取范围的首选方法是使用**$R**效用函数。

您可以使用简单的语法创建大范围的值，如下所示 -

```
$R(1, 10).inspect();

$R('a', 'e').inspect();

```

这将产生以下结果 -

```
['1, 2, 3, 4, 5, 6, 7, 8, 9, 10']

['a', 'b', 'c', 'd', 'e']

```

## include() 方法

此方法确定该值是否包含在范围内 -

### 句法

```
Range.include(value);

```

### 返回值

如果包含 value，则返回 true 值，否则返回 false。

### 例子

```
<html>
   <head>
      <title>Prototype examples</title>
      <script type = "text/javascript" src = "/javascript/prototype.js"></script>

      <script>
         function showResult() {
            alert ( "Test 1 : " + $R(1, 10).include(5));
            // Returns true

            alert ( "Test 2 : " + $R('a', 'h').include('x'));
            // Returns flase
         }
      </script>
   </head>

   <body>
      <p>Click the button to see the result.</p>
      <br />
      <br />
      <input type = "button" value = "Result" onclick = "showResult();"/>
   </body>
</html>

```

### 输出

[/prototype/src/prototype_ranges.htm](/prototype/src/prototype_ranges.htm)