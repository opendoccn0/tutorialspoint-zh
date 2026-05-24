# JavaScript 正则表达式 - (foo|bar|baz)

* * *

## 描述

(foo|bar|baz) 匹配任何指定的替代项。

## 例子

以下示例显示了 RegExp 表达式的用法。

[*现场演示*](http://tpcg.io/IN6gbYli) *```
<html>
   <head>
      <title>JavaScript RegExp</title>
   </head>

   <body>
      <script type = "text/javascript">
         var str = "foo abc";
         var pattern = /(foo|bar|baz)/g;

         var result = str.match(pattern);
         document.write("Test 1 - returned value : " +  result); 

         str = "bar baz";
         result = str.match(pattern);
         document.write("<br/>Test 2 - returned value : " +  result); 			 
      </script>
   </body>
</html>

```

## 输出

```
Test 1 - returned value : foo
Test 2 - returned value : bar,baz

```*