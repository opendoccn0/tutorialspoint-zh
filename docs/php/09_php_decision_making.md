# PHP - 决策

* * *

if、elseif ...else 和 switch 语句用于根据不同的条件做出决定。

您可以在代码中使用条件语句来做出决定。PHP 支持以下三种决策语句 -

![PHP 中的决策语句](img/b0bbffe2ee0d0a3dcbe289084a95c3c5.png)

*   **if...else 语句**- 如果您想在条件为真时执行一组代码，在条件不为真时执行另一组代码，请使用此语句

*   **elseif 语句**- 与 if...else 语句一起使用，如果多个条件之一为真，**则执行一组代码**

*   **switch 语句**- 如果您想选择要执行的多个代码块之一，请使用 Switch 语句。switch 语句用于避免长的 if..elseif..else 代码块。

## If...Else 语句

如果要在条件为 true 时执行某些代码，在条件为 false 时执行另一代码，请使用 if...else 语句。

### 句法

```
if (*condition*)
   *code to be executed if condition is true;*
else
   *code to be executed if condition is false;*

```

### 例子

以下示例将输出“周末愉快！” 如果当前日期是星期五，否则将输出“Have a beautiful day!”：

[*现场演示*](http://tpcg.io/NKqFAU) *```
<html>
   <body>

      <?php
         $d = date("D");

         if ($d == "Fri")
            echo "Have a nice weekend!"; 

         else
            echo "Have a nice day!"; 
      ?>

   </body>
</html>

```

它将产生以下结果 -

```
Have a nice weekend!

```

## ElseIf 语句

如果要在几个条件之一为 true 时执行某些代码，请使用 elseif 语句

### 句法

```
if (*condition*)
   *code to be executed if condition is true;*
elseif (*condition*)
   *code to be executed if condition is true;*
else
   *code to be executed if condition is false;*

```

### 例子

以下示例将输出“周末愉快！” 如果当天是星期五，则“周日愉快！” 如果当天是星期日。否则，它将输出“Have a beautiful day!” -

[*现场演示*](http://tpcg.io/YoZkua) *```
<html>
   <body>

      <?php
         $d = date("D");

         if ($d == "Fri")
            echo "Have a nice weekend!";

         elseif ($d == "Sun")
            echo "Have a nice Sunday!"; 

         else
            echo "Have a nice day!"; 
      ?>

   </body>
</html>

```

它将产生以下结果 -

```
Have a nice Weekend!

```

## Switch 语句

如果要选择要执行的多个代码块之一，请使用 Switch 语句。

switch 语句用于避免长的 if..elseif..else 代码块。

### 句法

```
switch (*expression*){
   case *label1:*
      *code to be executed if expression = label1;*
      break;  

   case *label2:*
      *code to be executed if expression = label2;*
      break;
      default:

   *code to be executed
   if expression is different 
   from both label1 and label2;*
}

```

### 例子

switch语句*的*工作方式不寻常。首先，它评估给定的表达式，然后寻找一个标签来匹配结果值。如果找到匹配值，则将执行与匹配标签关联的代码，或者如果没有标签匹配，则语句将执行任何指定的默认代码。

[*现场演示*](http://tpcg.io/MpShPB) *```
<html>
   <body>

      <?php
         $d = date("D");

         switch ($d){
            case "Mon":
               echo "Today is Monday";
               break;

            case "Tue":
               echo "Today is Tuesday";
               break;

            case "Wed":
               echo "Today is Wednesday";
               break;

            case "Thu":
               echo "Today is Thursday";
               break;

            case "Fri":
               echo "Today is Friday";
               break;

            case "Sat":
               echo "Today is Saturday";
               break;

            case "Sun":
               echo "Today is Sunday";
               break;

            default:
               echo "Wonder which day is this ?";
         }
      ?>

   </body>
</html>

```

它将产生以下结果 -

```
Today is Monday

```***