# JavaScript RegExp - source

## Description

`source`是`RegExp`对象的一个只读字符串属性。它包含正则表达式模式的文本。此文本不包括正则表达式字面量中使用的定界斜杠，也不包括"g"、"i"和"m"属性。

## Syntax

其语法如下：

```
RegExpObject.source
```

## Return Value

返回用于模式匹配的文本。

## Example

[Live Demo](http://tpcg.io/kRMlb2ho)

```
<html>
   <head>
      <title>JavaScript RegExp source Property</title>
   </head>

   <body>
      <script type = "text/javascript">
         var str = "Javascript is an interesting scripting language";
         var re = new RegExp( "script", "g" );

         re.test(str);
         document.write("The regular expression is : " +  re.source);
      </script>
   </body>
</html>
```

## Output

```
The regular expression is : script
```