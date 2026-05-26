# Objective-C 循环

---

可能存在一种情况，当您需要多次执行一段代码时。一般来说，语句是按顺序执行的：首先执行函数中的第一个语句，然后执行第二个语句，依此类推。编程语言提供了各种控制结构，允许更复杂的执行路径。循环语句允许我们多次执行一条语句或一组语句，以下是大多数编程语言中循环语句的一般形式 -

![循环架构](img/0c90e8361221cde80a23af9cb45f1823.png)

Objective-C 编程语言提供以下类型的循环来处理循环需求。单击以下链接查看其详细信息。

| 序号 | 循环类型和描述 |
| :--- | :--- |
| 1 | [while 循环](/objective_c/objective_c_while_loop.htm "Objective-C 中的 while 循环") 当给定条件为真时，重复一个语句或一组语句。它在执行循环体之前测试条件。 |
| 2 | [for循环](/objective_c/objective_c_for_loop.htm "Objective-C 中的 for 循环") 多次执行一系列语句并缩写管理循环变量的代码。 |
| 3 | [do...while 循环](/objective_c/objective_c_do_while_loop.htm "Objective-C 中的 do...while 循环") 与 `while` 语句类似，只不过它测试循环体末尾的条件。 |
| 4 | [嵌套循环](/objective_c/objective_c_nested_loops.htm "Objective-C 中的嵌套循环") 您可以在任何另一个 `while`、`for` 或 `do..while` 循环中使用一个或多个循环。 |

## 循环控制语句

循环控制语句改变其正常顺序的执行。当执行离开作用域时，在该作用域中创建的所有自动对象都将被销毁。

Objective-C 支持以下控制语句。单击以下链接查看其详细信息。

| 序号 | 控制语句和描述 |
| :--- | :--- |
| 1 | [中断语句](/objective_c/objective_c_break_statement.htm "Objective-C 中的break语句") 终止`循环`或`switch`语句并将执行转移到紧随循环或 `switch` 之后的语句。 |
| 2 | [继续声明](/objective_c/objective_c_continue_statement.htm "Objective-C 中的 continue 语句") 导致循环跳过其主体的其余部分并在重复之前立即重新测试其条件。 |

## 无限循环

如果条件永远不会变为假，则循环将成为无限循环。`for`循环传统上用于此目的。由于构成 `for` 循环的三个表达式都不是必需的，因此您可以通过将条件表达式留空来创建无限循环。

```objective-c
#import <Foundation/Foundation.h>

int main () {

   for( ; ; ) {
      NSLog(@"This loop will run forever.\n");
   }

   return 0;
}
```

当条件表达式不存在时，假定为真。您可能有一个初始化和增量表达式，但 Objective-C 程序员更常用`for(;;)`构造来表示无限循环。