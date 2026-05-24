# JavaScript 正则表达式 - [az]

* * *

## 描述

**[az] 匹配从小写a**到小写**z**的任何字符。

## 例子

以下示例显示了 RegExp 表达式的用法。

[*现场演示*](http://tpcg.io/mrDQI6Uz) *```
<html>
   <head>
      <title>JavaScript RegExp</title>
   </head>

   <body>
      <script type = "text/javascript">
         var str = "first";
         var pattern = /[a-z]/g;

         var result = str.match(pattern);
         document.write("Test 1 - returned value : " +  result); 

         str = "Second";
         result = str.match(pattern);
         document.write("<br/>Test 2 - returned value : " +  result); 	 		 
      </script>
   </body>
</html>

```

## 输出

```
Test 1 - returned value : f,i,r,s,t
Test 2 - returned value : e,c,o,n,d 

```*