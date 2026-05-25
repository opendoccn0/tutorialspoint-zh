# 设计模式-解释器模式

解释器模式提供了一种评估语言语法或表达的方法。这种类型的模式属于Behave模式。该模式涉及实现一个表达式接口，该接口告诉解释特定的上下文。该模式用于 SQL 解析、符号处理引擎等。

## 执行

我们将创建一个接口 `Expression` 和实现该 `Expression` 接口的具体类。定义了一个 `TerminalExpression` 类，它充当相关上下文的主要解释器。其他类 `OrExpression`、`AndExpression` 用于创建组合表达式。

我们的演示类 `InterpreterPatternDemo` 将使用 `Expression` 类来创建规则并演示表达式的解析。

![解释器模式 UML 图](img/90c9a7e845947fd793360329d2d60c71.png)

## 步骤1

创建表达式接口。

`表达式.java`

```java
public interface Expression {
   public boolean interpret(String context);
}
```

## 步骤2

创建实现上述接口的具体类。

`终端表达式.java`

```java
public class TerminalExpression implements Expression {

   private String data;

   public TerminalExpression(String data){
      this.data = data; 
   }

   @Override
   public boolean interpret(String context) {

      if(context.contains(data)){
         return true;
      }
      return false;
   }
}
```

`OrExpression.java`

```java
public class OrExpression implements Expression {

   private Expression expr1 = null;
   private Expression expr2 = null;

   public OrExpression(Expression expr1, Expression expr2) { 
      this.expr1 = expr1;
      this.expr2 = expr2;
   }

   @Override
   public boolean interpret(String context) {		
      return expr1.interpret(context) || expr2.interpret(context);
   }
}
```

`AndExpression.java`

```java
public class AndExpression implements Expression {

   private Expression expr1 = null;
   private Expression expr2 = null;

   public AndExpression(Expression expr1, Expression expr2) { 
      this.expr1 = expr1;
      this.expr2 = expr2;
   }

   @Override
   public boolean interpret(String context) {		
      return expr1.interpret(context) && expr2.interpret(context);
   }
}
```

## 步骤3

`InterpreterPatternDemo` 使用 `Expression` 类创建规则，然后解析它们。

`InterpreterPatternDemo.java`

```java
public class InterpreterPatternDemo {

   //Rule: Robert and John are male
   public static Expression getMaleExpression(){
      Expression robert = new TerminalExpression("Robert");
      Expression john = new TerminalExpression("John");
      return new OrExpression(robert, john);		
   }

   //Rule: Julie is a married women
   public static Expression getMarriedWomanExpression(){
      Expression julie = new TerminalExpression("Julie");
      Expression married = new TerminalExpression("Married");
      return new AndExpression(julie, married);		
   }

   public static void main(String[] args) {
      Expression isMale = getMaleExpression();
      Expression isMarriedWoman = getMarriedWomanExpression();

      System.out.println("John is male? " + isMale.interpret("John"));
      System.out.println("Julie is a married women? " + isMarriedWoman.interpret("Married Julie"));
   }
}
```

## 步骤4

验证输出。

```
John is male? true
Julie is a married women? true
```