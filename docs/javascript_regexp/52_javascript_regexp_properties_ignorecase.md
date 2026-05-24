# JavaScript 正则表达式 - 忽略大小写

* * *

## 描述

**ignoreCase**是 RegExp 对象的只读布尔属性。它指定特定的正则表达式是否执行不区分大小写的匹配，即它是否是使用“i”属性创建的。

## 句法

其语法如下 -

```
RegExpObject.ignoreCase

```

## 返回值

如果设置了“i”修饰符，则返回“TRUE”，否则返回“FALSE”。

## 例子

[*现场演示*](http://tpcg.io/w0stfWbM) *```
<html>   
   <head>
      <title>JavaScript RegExp ignoreCase Property</title>
   </head>

   <body>
      <script type = "text/javascript">
         var re = new RegExp( "string" );

         if ( re.ignoreCase ) {
            document.write("Test1-ignoreCase property is set"); 
         } else {
            document.write("Test1-ignoreCase property is not set"); 
         }
         re = new RegExp( "string", "i" );

         if ( re.ignoreCase ) {
            document.write("<br/>Test2-ignoreCase property is set"); 
         } else {
            document.write("<br/>Test2-ignoreCase property is not set"); 
         }
      </script>      
   </body>
</html>

```

## 输出

```
Test1 - ignoreCase property is not set
Test2 - ignoreCase property is set 

```*