# JavaScript 正则表达式 - toSource

* * *

## 描述

toSource**方法**字符串表示对象的源代码。此方法并不适用于所有浏览器。

此方法并不适用于所有浏览器。

## 句法

其语法如下 -

```
RegExpObject.toSource();

```

## 返回值

返回表示对象源代码的字符串。

## 例子

尝试以下示例程序。

```
<html>
   <head>
      <title>JavaScript RegExp toSource Method</title>
   </head>

   <body>
      <script type = "text/javascript">
         var str = "Javascript is an interesting scripting language";
         var re = new RegExp( "script", "g" );

         var result = re.toSource(str);
         document.write("Test 1 - returned value : " +  result); 

         re = new RegExp( "/", "g" );

         var result = re.toSource(str);
         document.write("<br />Test 2 - returned value : " +  result); 
      </script>
   </body>
</html>

```

## 输出

```
Test 1 - returned value : /script/g
Test 2 - returned value : /\//g

```