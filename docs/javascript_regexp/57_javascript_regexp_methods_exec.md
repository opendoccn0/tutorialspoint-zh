# JavaScript 正则表达式 - 执行

* * *

## 描述

exec方法**在**字符串中搜索与正则表达式匹配的文本。如果找到匹配项，则返回结果数组；否则，返回 null。

## 句法

其语法如下 -

```
RegExpObject.exec( string );

```

## 参数详情

**string** - 要搜索的字符串

## 返回值

如果找到匹配则返回匹配的文本，如果没有则返回 null。

## 例子

```
<html>
   <head>
      <title>JavaScript RegExp exec Method</title>
   </head>

   <body>
      <script type = "text/javascript">
         var str = "Javascript is an interesting scripting language";
         var re = new RegExp( "script", "g" );

         var result = re.exec(str);
         document.write("Test 1 - returned value : " +  result); 

         re = new RegExp( "pushing", "g" );

         var result = re.exec(str);
         document.write("<br />Test 2 - returned value : " +  result); 
      </script>
   </body>
</html>

```

## 输出

```
Test 1 - returned value : script
Test 2 - returned value : null 

```