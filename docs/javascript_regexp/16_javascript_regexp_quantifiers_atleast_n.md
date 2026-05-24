# JavaScript 正则表达式 - p{N,}

* * *

## 描述

p{N,} 匹配任何至少包含 N 个 p 序列的字符串。

## 例子

以下示例显示了 RegExp 表达式的用法。

[*现场演示*](http://tpcg.io/GJjqzxXd) *```
<html>
   <head>
      <title>JavaScript RegExp</title>
   </head>

   <body>
      <script type = "text/javascript">
         var str = "abcpp";
         var pattern = /p{2,}/g;

         var result = str.match(pattern);
         document.write("Test 1 - returned value : " +  result); 

         str = "abcp";
         result = str.match(pattern);
         document.write("<br/>Test 2 - returned value : " +  result); 	 		 
      </script>
   </body>
</html>

```

## 输出

```
Test 1 - returned value : pp
Test 2 - returned value : null

```*