# Dart 编程 - 循环

* * *

有时，某些指令需要重复执行。循环是实现相同目的的理想方法。循环代表一组必须重复的指令。在循环的上下文中，重复称为**迭代**。

下图说明了循环的分类 -

![循环的分类](img/24a4c99323e59dbcc18126003b786e08.png)

让我们从定循环开始讨论。迭代次数是确定/固定的循环称为**确定循环**。

| 先生编号 | 循环和描述 |
| 1 | [for循环](/dart_programming/dart_programming_for_loop.htm)for**循环**是确定循环的实现。for 循环执行代码块指定的次数。它可用于迭代一组固定的值，例如数组 |
| 2 | [for...in 循环](/dart_programming/dart_programming_for_in_loop.htm)for...in 循环用于循环访问对象的属性。 |

继续，现在让我们讨论无限循环。当循环中的迭代次数不确定或未知时，使用不定循环。可以使用以下方式实现不定循环 -

| 先生编号 | 循环和描述 |
| 1 | [while 循环](/dart_programming/dart_programming_while_loop.htm)每次指定的条件计算结果为 true 时，while 循环都会执行指令。换句话说，循环在执行代码块之前评估条件。 |
| 2 | [do…while 循环](/dart_programming/dart_programming_do_while_loop.htm)do...while 循环与 while 循环类似，不同之处在于 do...while 循环不会在循环第一次执行时评估条件。 |

现在让我们继续讨论Dart 的**循环控制语句。**

| 先生编号 | 控制语句和描述 |
| 1 | [中断语句](/dart_programming/dart_programming_break_statement.htm)Break语句用于从构造中取出控制权**。**在循环中使用**break**会导致程序退出循环。**以下是break**语句的示例。 |
| 2 | [继续声明](/dart_programming/dart_programming_continue_statement.htm)continue语句跳过当前迭代中的后续语句，并将控制权返回到循环**的**开头。 |

## 使用标签来控制流程

标签只是一个标识符，后跟一个冒号 (:)，应用于语句或代码块**。**标签可以与**中断**和**继续**一起使用，以更精确地控制流量。

**“继续”**或**“中断”**语句及其标签名称之间不允许有换行符。此外，标签名称和关联循环之间不应有任何其他语句。

### 示例：带有 Break 的标签

[*现场演示*](http://tpcg.io/CknGZL) *```
void main() { 
   outerloop: // This is the label name 

   for (var i = 0; i < 5; i++) { 
      print("Innerloop: ${i}"); 
      innerloop: 

      for (var j = 0; j < 5; j++) { 
         if (j > 3 ) break ; 

         // Quit the innermost loop 
         if (i == 2) break innerloop; 

         // Do the same thing 
         if (i == 4) break outerloop; 

         // Quit the outer loop 
         print("Innerloop: ${j}"); 
      } 
   } 
}

```

成功执行上述代码后将显示以下**输出。**

```
Innerloop: 0
Innerloop: 0
Innerloop: 1
Innerloop: 2
Innerloop: 3
Innerloop: 1
Innerloop: 0
Innerloop: 1
Innerloop: 2
Innerloop: 3
Innerloop: 2
Innerloop: 3
Innerloop: 0
Innerloop: 1
Innerloop: 2
Innerloop: 3
Innerloop: 4

```

### 示例：带有 continue 的标签

[*现场演示*](http://tpcg.io/C8fJ95) *```
void main() { 
   outerloop: // This is the label name 

   for (var i = 0; i < 3; i++) { 
      print("Outerloop:${i}"); 

      for (var j = 0; j < 5; j++) { 
         if (j == 3){ 
            continue outerloop; 
         } 
         print("Innerloop:${j}"); 
      } 
   } 
}

```

成功执行上述代码后将显示以下输出。

```
Outerloop: 0 
Innerloop: 0 
Innerloop: 1 
Innerloop: 2 

Outerloop: 1 
Innerloop: 0 
Innerloop: 1 
Innerloop: 2 

Outerloop: 2 
Innerloop: 0 
Innerloop: 1 
Innerloop: 2 

```**