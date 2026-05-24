# PHP 7 - 宇宙飞船操作员

* * *

PHP 7 中引入了一个新功能，太空船运算符。它用于比较两个表达式。当第一个表达式分别小于、等于或大于第二个表达式时，它返回 -1、0 或 1。

## 例子

[*现场演示*](http://tpcg.io/i6GSGn) *```
<?php
   //integer comparison
   print( 1 <=> 1);print("<br/>");
   print( 1 <=> 2);print("<br/>");
   print( 2 <=> 1);print("<br/>");
   print("<br/>");
   //float comparison
   print( 1.5 <=> 1.5);print("<br/>");
   print( 1.5 <=> 2.5);print("<br/>");
   print( 2.5 <=> 1.5);print("<br/>");
   print("<br/>");
   //string comparison
   print( "a" <=> "a");print("<br/>");
   print( "a" <=> "b");print("<br/>");
   print( "b" <=> "a");print("<br/>");
?>

```

它产生以下浏览器输出 -

```
0
-1
1

0
-1
1

0
-1
1

```*