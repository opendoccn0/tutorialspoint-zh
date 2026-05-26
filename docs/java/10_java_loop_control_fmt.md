# Java - 循环控制

可能存在这样的情况：您需要多次执行一段代码。一般来说，语句是按顺序执行的：首先执行函数中的第一个语句，然后执行第二个语句，依此类推。

编程语言提供了各种控制结构，允许更复杂的执行路径。

循环语句允许我们多次执行一条语句或一组语句，以下是大多数编程语言中循环语句的一般形式-

![循环架构](img/6841e096bcc311214d245c81a456778c.png)

Java 编程语言提供以下类型的循环来处理循环需求。单击以下链接查看其详细信息。

| 先生。 | 循环和描述 |
| --- | --- |
| 1 | [`while` 循环](/java/java_while_loop.htm)当给定条件为真时，重复一个语句或一组语句。它在执行循环体之前测试条件。 |
| 2 | [`for`循环](/java/java_for_loop.htm)多次执行一系列语句并缩写管理循环变量的代码。 |
| 3 | [`do...while` 循环](/java/java_do_while_loop.htm)与 `while` 语句类似，只不过它测试循环体末尾的条件。 |

## 循环控制语句

循环控制语句改变其正常顺序的执行。当执行离开作用域时，在该作用域中创建的所有自动对象都将被销毁。

Java 支持以下控制语句。单击以下链接查看其详细信息。

| 先生。 | 控制语句和描述 |
| --- | --- |
| 1 | [`break` 语句](/java/java_break_statement.htm)终止`循环`或`switch`语句并将执行转移到紧随循环或 `switch` 之后的语句。 |
| 2 | [`continue` 声明](/java/java_continue_statement.htm)导致循环跳过其主体的其余部分并在重复之前立即重新测试其条件。 |

## Java 中增强的 for 循环

从 Java 5 开始，引入了增强的 for 循环。这主要用于遍历包括数组在内的元素集合。

### 句法

以下是增强 `for` 循环的语法 -

```
for(declaration : expression) {
   // Statements
}
```

*   `声明` - 新声明的块变量的类型与您正在访问的数组元素兼容。该变量将在 `for` 块中可用，并且其值将与当前数组元素相同。

*   `表达式` - 其计算结果为您需要循环遍历的数组。该表达式可以是数组变量或返回数组的方法调用。

### 例子

在此示例中，我们展示了如何使用 `foreach` 循环来打印数组的内容。在这里，我们创建一个整数数组并为其初始化一些值。然后使用 `foreach` 循环打印每个数字。创建另一个作为名称的字符串数组，并使用 `foreach` 循环迭代打印每个元素。

```
public class Test {

   public static void main(String args[]) {
      int [] numbers = {10, 20, 30, 40, 50};

      for(int x : numbers ) {
         System.out.print( x );
         System.out.print(",");
      }
      System.out.print("\n");
      String [] names = {"James", "Larry", "Tom", "Lacy"};

      for( String name : names ) {
         System.out.print( name );
         System.out.print(",");
      }
   }
}
```

### 输出

```
10, 20, 30, 40, 50,
James, Larry, Tom, Lacy,
```

[`For Each` 循环](/java/java_foreach_loop.htm)的更多示例

## 下一步是什么？

在下一章中，我们将学习 Java 编程中的决策语句。