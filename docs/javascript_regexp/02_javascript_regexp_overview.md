# JavaScript 正则表达式 - 概述

* * *

正则表达式是描述字符模式的对象。

JavaScript **RegExp**类表示正则表达式，String 和**RegExp**都定义了使用正则表达式对文本执行强大的模式匹配以及搜索和替换功能的方法。

### 句法

**可以使用RegExp ()**构造函数定义正则表达式，如下所示 -

```
var pattern = new RegExp(pattern, attributes);
or simply
var pattern = /pattern/attributes;

```

这是参数的描述 -

*   **pattern** - 指定正则表达式或另一个正则表达式的模式的字符串。

*   **属性**- 包含任何“g”、“i”和“m”属性的可选字符串，分别指定全局匹配、不区分大小写和多行匹配。

## 例子

以下示例显示了使用 RegExp 来检查给定文本中是否存在字符串。

[*现场演示*](http://tpcg.io/jEFe6FaN) *```
<html>
   <head>
      <title>JavaScript RegExp</title>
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