# JavaScript 正则表达式 - p(hp)*

* * *

## 描述

p(hp)* 匹配包含 ap 后跟零个或多个序列 hp 实例的任何字符串。

## 例子

以下示例显示了 RegExp 表达式的用法。

[*现场演示*](http://tpcg.io/sZWnIC9Y) *```
<html>
   <head>
      <title>JavaScript RegExp</title>
   </head>

   <body>
      <script type = "text/javascript">
		 var str = "phphp";
         var pattern = /p(hp)*/g;

         var result = str.match(pattern);
         document.write("Test 1 - returned value : " +  result); 

         str = "pap";
         result = str.match(pattern);
         document.write("<br/>Test 2 - returned value : " +  result); 	 		 
      </script>
   </body>
</html>

```

## 输出

```
Test 1 - returned value : phphp
Test 2 - returned value : p,p

```*