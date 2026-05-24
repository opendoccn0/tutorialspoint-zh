# JavaScript 正则表达式 - LastIndex

* * *

## 描述

**lastIndex** RegExp 对象的读/写属性。对于设置了“g”属性的正则表达式，它包含一个整数，指定紧随 RegExp.exec **()**和**RegExp.test()**方法找到的最后一个匹配项之后的字符位置。这些方法使用此属性作为它们进行的下一次搜索的起点。

此属性允许您重复调用这些方法，循环遍历字符串中的所有匹配项，并且仅在设置了“g”修饰符时才有效。

该属性是读/写的，因此您可以随时设置它以指定下一次搜索应在目标字符串中开始的位置。**当exec()**和**test()**找不到匹配项（或另一个匹配项）时，它们会自动将**lastIndex重置为 0。**

## 句法

其语法如下 -

```
RegExpObject.lastIndex

```

## 返回值

返回一个整数，指定紧随最后一个匹配项之后的字符位置。

## 例子

[*现场演示*](http://tpcg.io/cTeTJQc6) *```
<html>
   <head>
      <title>JavaScript RegExp lastIndex Property</title>
   </head>

   <body>      
      <script type = "text/javascript">
         var str = "Javascript is an interesting scripting language";
         var re = new RegExp( "script", "g" );

         re.test(str);
         document.write("Test 1 - Current Index: " +  re.lastIndex); 

         re.test(str);
         document.write("<br />Test 2 - Current Index: " + re.lastIndex); 
      </script>      
   </body>
</html>

```

## 输出

```
Test 1 - Current Index: 10
Test 2 - Current Index: 35 

```*