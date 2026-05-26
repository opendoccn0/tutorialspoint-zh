# Java - 决策

决策结构具有要由程序评估或测试的一个或多个条件，以及如果确定条件为真则要执行的一个或多个语句，以及可选地，如果确定条件则要执行的其他语句是假的。

以下是大多数编程语言中典型决策结构的一般形式 -

![决策](img/a64ea0e2f566af7a88b5d689dbb7531e.png)

Java 编程语言提供以下类型的决策语句。单击以下链接查看其详细信息。

| 先生。 | 声明及说明 |
| --- | --- |
| 1 | [`if` 语句](/java/if_statement_in_java.htm) `if` 语句由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [`if...else` 语句](/java/if_else_statement_in_java.htm) `if` 语句后面可以跟一个可选的 `else` 语句，该语句在布尔表达式为 false 时执行。 |
| 3 | [嵌套 `if` 语句](/java/nested_if_statements_in_java.htm) 您可以在另一个 `if` 或 `else if` 语句中使用一个 `if` 或 `else if` 语句。 |
| 4 | [`switch`语句](/java/switch_statement_in_java.htm) `switch`语句允许测试变量是否与值列表相等。 |

## 这 ？： 操作员

我们已经介绍了条件运算符 `? ：` 在上一章中可以用来替换 `if...else` 语句。它具有以下一般形式 -

```
Exp1 ? Exp2 : Exp3;
```

其中 `Exp1`、`Exp2` 和 `Exp3` 是表达式。注意冒号的使用和位置。

为了确定整个表达式的值，首先对 `exp1` 进行求值。

*   如果 `exp1` 的值为 true，则 `Exp2` 的值将是整个表达式的值。
*   如果 `exp1` 的值为 false，则计算 `Exp3` 并且其值成为整个表达式的值。

## 例子

在此示例中，我们创建两个变量 `a` 和 `b`，并使用三元运算符确定 `b` 的值并将其打印出来。

```
public class Test {
   public static void main(String args[]) {
      int a, b;
      a = 10;
      b = (a == 1) ? 20: 30;
      System.out.println( "Value of b is : " +  b );
      b = (a == 10) ? 20: 30;
      System.out.println( "Value of b is : " + b );
   }
}
```

## 输出

```
Value of b is : 30
Value of b is : 20
```

## 下一步是什么？

在下一章中，我们将讨论 Java 语言中的 `Number` 类（位于 `java.lang` 包中）及其子类。

我们将研究一些您将使用这些类的实例化而不是原始数据类型的情况，以及使用数字时需要了解的格式化、数学函数等类。