# Java 8 - Lambda 表达式

Java 8 中引入了 Lambda 表达式，被誉为 Java 8 最大的特性。Lambda 表达式方便了函数式编程，大大简化了开发。

## 句法

lambda 表达式具有以下语法特征。

```
parameter -> expression body
```

以下是 lambda 表达式的重要特征。

*   **可选类型声明**- 无需声明参数的类型。编译器可以从参数的值推断出相同的结果。
*   **参数周围的可选括号**- 无需在括号中声明单个参数。对于多个参数，需要括号。
*   **可选大括号**- 如果表达式主体包含单个语句，则无需在表达式主体中使用大括号。
*   **可选 return 关键字**- 如果主体具有单个表达式来返回值，则编译器会自动返回值。需要大括号来指示表达式返回值。

## Lambda 表达式示例

使用您选择的任何编辑器（例如 `C:\> JAVA`）创建以下 Java 程序。

### `Java8Tester.java`

[现场演示](http://tpcg.io/UV2lea)

```java
public class Java8Tester {

   public static void main(String args[]) {
      Java8Tester tester = new Java8Tester();

      //with type declaration
      MathOperation addition = (int a, int b) -> a + b;

      //with out type declaration
      MathOperation subtraction = (a, b) -> a - b;

      //with return statement along with curly braces
      MathOperation multiplication = (int a, int b) -> { return a * b; };

      //without return statement and without curly braces
      MathOperation division = (int a, int b) -> a / b;

      System.out.println("10 + 5 = " + tester.operate(10, 5, addition));
      System.out.println("10 - 5 = " + tester.operate(10, 5, subtraction));
      System.out.println("10 x 5 = " + tester.operate(10, 5, multiplication));
      System.out.println("10 / 5 = " + tester.operate(10, 5, division));

      //without parenthesis
      GreetingService greetService1 = message ->
      System.out.println("Hello " + message);

      //with parenthesis
      GreetingService greetService2 = (message) ->
      System.out.println("Hello " + message);

      greetService1.sayMessage("Mahesh");
      greetService2.sayMessage("Suresh");
   }

   interface MathOperation {
      int operation(int a, int b);
   }

   interface GreetingService {
      void sayMessage(String message);
   }

   private int operate(int a, int b, MathOperation mathOperation) {
      return mathOperation.operation(a, b);
   }
}
```

### 验证结果

使用`javac`编译器编译该类，如下所示 -

```
C:\JAVA>javac Java8Tester.java
```

现在运行 `Java8Tester`，如下所示 -

```
C:\JAVA>java Java8Tester
```

它应该产生以下输出 -

```
10 + 5 = 15
10 - 5 = 5
10 x 5 = 50
10 / 5 = 2
Hello Mahesh
Hello Suresh
```

以下是上述示例中需要考虑的要点。

*   Lambda 表达式主要用于定义函数接口的内联实现，即仅具有单个方法的接口。在上面的例子中，我们使用了各种类型的lambda表达式来定义`MathOperation`接口的`operation`方法。然后我们定义了`GreetingService`的`sayMessage`的实现。
*   Lambda 表达式消除了对匿名类的需要，并为 Java 提供了非常简单但强大的函数式编程能力。

## 范围

使用 lambda 表达式，您可以引用任何最终变量或有效最终变量（仅分配一次）。如果第二次为变量赋值，则 Lambda 表达式会引发编译错误。

### 范围示例

使用您选择的任何编辑器（例如 `C:\> JAVA`）创建以下 Java 程序。

### `Java8Tester.java`

[现场演示](http://tpcg.io/fb3D2b)

```java
public class Java8Tester {

   final static String salutation = "Hello! ";

   public static void main(String args[]) {
      GreetingService greetService1 = message -> 
      System.out.println(salutation + message);
      greetService1.sayMessage("Mahesh");
   }

   interface GreetingService {
      void sayMessage(String message);
   }
}
```

### 验证结果

使用`javac`编译器编译该类，如下所示 -

```
C:\JAVA>javac Java8Tester.java
```

现在运行 `Java8Tester`，如下所示 -

```
C:\JAVA>java Java8Tester
```

它应该产生以下输出 -

```
Hello! Mahesh
```