# JavaScript RegExp - [0-9]

## Description

`[0-9]` 匹配从 0 到 9 的任意十进制数字。

## Example

以下示例展示了 RegExp 表达式的用法。

[在线演示](http://tpcg.io/jGeETXKT)

```html
<html>
   <head>
      <title>JavaScript RegExp</title>
   </head>

<body>
      <script type = "text/javascript">
         var str = "first";
         var pattern = /[0-9]/g;

         var result = str.match(pattern);
         document.write("Test 1 - returned value : " +  result);

         str = "2nd";
         result = str.match(pattern);
         document.write("<br/>Test 2 - returned value : " +  result);
      </script>
   </body>
</html>
```

## Output

```
Test 1 - returned value : null
Test 2 - returned value : 2
```