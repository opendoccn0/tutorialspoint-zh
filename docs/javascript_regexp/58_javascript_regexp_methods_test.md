# JavaScript 正则表达式 - 测试

* * *

## 描述

测试方法在字符串中搜索与正则表达式匹配的文本**。**如果找到匹配，则返回 true；否则，返回 false。

## 句法

其语法如下 -

```
RegExpObject.test( string );

```

## 参数详情

**string** - 要搜索的字符串

## 返回值

如果找到匹配则返回匹配的文本，如果没有则返回 null。

## 例子

[*现场演示*](http://tpcg.io/zoeFQN3e) *```
<html>
   <head>
      <title>JavaScript RegExp test Method</title>
   </head>

   <body>
      <script type = "text/javascript">
         var str = "Javascript is an interesting scripting language";
         var re = new RegExp( "script", "g" );

         var result = re.test(str);
         document.write("Test 1 - returned value : " +  result); 

         re = new RegExp( "pushing", "g" );

         var result = re.test(str);
         document.write("<br />Test 2 - returned value : " +  result); 
      </script>
   </body>
</html>

```

## 输出

```
Test 1 - returned value : true
Test 2 - returned value : false 

```*