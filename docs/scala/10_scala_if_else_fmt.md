# Scala - IF ELSE 语句

本章将带您了解 Scala 编程中的条件构造语句。以下是大多数编程语言中常见的典型决策 IF...ELSE 结构的一般形式。

## 流程图

下面是条件语句的流程图。

![Scala IF...ELSE 结构](img/d816dded2815d682e5d277eccf23be59.png)

## if 语句

“if”语句由一个布尔表达式后跟一个或多个语句组成。

### 句法

“if”语句的语法如下。

```
if(Boolean_expression) {
   // Statements will execute if the Boolean expression is true
}
```

如果布尔表达式的计算结果为 `true`，则将执行“if”表达式内的代码块。如果不是，则将执行“if”表达式结束后（右花括号后）的第一组代码。

尝试以下示例程序来理解 Scala 编程语言中的条件表达式（if 表达式）。

### 例子

```
object Demo {
   def main(args: Array[String]) {
      var x = 10;

      if( x < 20 ){
         println("This is if statement");
      }
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo
```

### 输出

```
This is if statement
```

## 如果-否则语句

“if”语句后面可以跟一个可选的 *else* 语句，该语句在布尔表达式为 `false` 时执行。

### 句法

`if...else` 的语法是 -

```
if(Boolean_expression){
   //Executes when the Boolean expression is true
} else{
   //Executes when the Boolean expression is false
}
```

尝试以下示例程序来理解 Scala 编程语言中的条件语句（if-else 语句）。

### 例子

```
object Demo {
   def main(args: Array[String]) {
      var x = 30;

      if( x < 20 ){
         println("This is if statement");
      } else {
         println("This is else statement");
      }
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo
```

### 输出

```
This is else statement
```

## if-else-if-else 语句

“if”语句后面可以跟一个可选的“ *else if...else* ”语句，这对于使用单个 `if...else if` 语句测试各种条件非常有用。

使用 `if`、 `else if`、 `else` 语句时，有几点需要记住。

*   `if` 可以有 0 个或 1 个 `else`，并且它必须位于任何 `else if` 之后。

*   一个“if”可以有零到多个 `else if`，并且它们必须位于 `else` 之前。

*   一旦 `else if` 成功，剩下的 `else if` 或 `else` 都不会被测试。

### 句法

以下是“if...else if...else”的语法如下 -

```
if(Boolean_expression 1){
   //Executes when the Boolean expression 1 is true
} else if(Boolean_expression 2){
   //Executes when the Boolean expression 2 is true
} else if(Boolean_expression 3){
   //Executes when the Boolean expression 3 is true
} else {
   //Executes when the none of the above condition is true.
}
```

尝试以下示例程序来理解 Scala 编程语言中的条件语句（if-else-if-else 语句）。

### 例子

```
object Demo {
   def main(args: Array[String]) {
      var x = 30;

      if( x == 10 ){
         println("Value of X is 10");
      } else if( x == 20 ){
         println("Value of X is 20");
      } else if( x == 30 ){
         println("Value of X is 30");
      } else{
         println("This is else statement");
      }
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo
```

### 输出

```
Value of X is 30
```

## 嵌套 if-else 语句

嵌套 `if-else` 语句始终是合法的，这意味着您可以在另一个 `if` 或 `else-if` 语句中使用一个 `if` 或 `else-if` 语句。

### 句法

嵌套 `if-else` 的语法如下 -

```
if(Boolean_expression 1){
   //Executes when the Boolean expression 1 is true

   if(Boolean_expression 2){
      //Executes when the Boolean expression 2 is true
   }
}
```

尝试以下示例程序来理解 Scala 编程语言中的条件语句（嵌套 if 语句）。

### 例子

```
object Demo {
   def main(args: Array[String]) {
      var x = 30;
      var y = 10;

      if( x == 30 ){
         if( y == 10 ){
            println("X = 30 and Y = 10");
         }
      }
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo
```

### 输出

```
X = 30 and Y = 10
```