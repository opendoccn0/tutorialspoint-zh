# JavaScript RegExp - 构造函数

* * *

## 描述

它返回对创建实例原型的数组函数的引用。

## 句法

其语法如下 -

```
RegExp.constructor

```

## 返回值

返回创建该对象实例的函数。

## 例子

以下示例显示了 RegExp 表达式的用法。

[*现场演示*](http://tpcg.io/gUoJlLcw) *```
<html>   
   <head>
      <title>JavaScript RegExp constructor Property</title>
   </head>

   <body>      
      <script type = "text/javascript">
         var re = new RegExp( "string" );
         document.write("re.constructor is:" + re.constructor); 
      </script>      
   </body>
</html>

```

## 输出

```
re.constructor is: function RegExp() { [native code] } 

```*