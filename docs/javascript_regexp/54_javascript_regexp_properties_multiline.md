# JavaScript RegExp - 多行

* * *

## 描述

**multiline**是 RegExp 对象的只读布尔属性。它指定特定的正则表达式是否执行多行匹配，即它是否是使用“m”属性创建的。

## 句法

其语法如下 -

```
RegExpObject.multiline

```

## 返回值

如果设置了“m”修饰符，则返回“TRUE”，否则返回“FALSE”。

## 例子

[*现场演示*](http://tpcg.io/bfLnwP87) *```
<html>   
   <head>
      <title>JavaScript RegExp multiline Property</title>
   </head>

   <body>      
      <script type = "text/javascript">
         var re = new RegExp( "string" );

         if ( re.multiline ) {
            document.write("Test1-multiline property is set"); 
         } else {
            document.write("Test1-multiline property is not set"); 
         }
         re = new RegExp( "string", "m" );

         if ( re.multiline ) {
            document.write("<br/>Test2-multiline property is set"); 
         } else {
            document.write("<br/>Test2-multiline property is not set"); 
         }
      </script>      
   </body>
</html>

```

## 输出

```
Test1 - multiline property is not set
Test2 - multiline property is set

```*