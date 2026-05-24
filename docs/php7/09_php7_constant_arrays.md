# PHP 7 - 常量数组

* * *

现在可以使用**Define()**函数定义数组常量。在 PHP 5.6 中，只能使用**const**关键字定义它们。

## 例子

[*现场演示*](http://tpcg.io/SwGGzo) *```
<?php
   //define a array using define function
   define('animals', [
      'dog',
      'cat',
      'bird'
   ]);
   print(animals[1]);
?>

```

它产生以下浏览器输出 -

```
cat

```*