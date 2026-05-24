# PHP 7 - 闭包::call()

* * *

**添加**Closure::call()方法作为临时将对象范围绑定到闭包并调用它的简写方式。****与 PHP 5.6 的bindTo**相比，它的性能要快得多。**

 **## 示例 - PHP 7 之前的版本

[*现场演示*](http://tpcg.io/oKuqY6) *```
<?php
   class A {
      private $x = 1;
   }

   // Define a closure Pre PHP 7 code
   $getValue = function() {
      return $this->x;
   };

   // Bind a clousure
   $value = $getValue->bindTo(new A, 'A'); 

   print($value());
?>

```

它产生以下浏览器输出 -

```
1

```

## 示例 - PHP 7+

[*现场演示*](http://tpcg.io/2geaVU) *```
<?php
   class A {
      private $x = 1;
   }

   // PHP 7+ code, Define
   $value = function() {
      return $this->x;
   };

   print($value->call(new A));
?>

```

它产生以下浏览器输出 -

```
1

```****