# Groovy - 可选

***

Groovy 是一种“可选”类型的语言，在理解该语言的基础知识时，这种区别非常重要。与 `Java` 相比，`Java` 是一种“强”类型语言，编译器知道每个变量的所有类型，并且可以在编译时理解和遵守契约。这意味着可以在编译时确定方法调用。

在 `Groovy` 中编写代码时，开发人员可以灵活地提供或不提供类型。这可以在实现上提供一些简单性，并且如果使用得当，可以以健壮和动态的方式为您的应用程序提供服务。

在 `Groovy` 中，可选类型是通过 `def` 关键字完成的。以下是 `def` 方法的用法示例：

[*现场演示*](http://tpcg.io/5BmZfv)

```groovy
class Example { 
   static void main(String[] args) { 
      // Example of an Integer using def 
      def a = 100; 
      println(a);

      // Example of an float using def 
      def b = 100.10; 
      println(b);

      // Example of an Double using def 
      def c = 100.101; 
      println(c);

      // Example of an String using def 
      def d = "HelloWorld"; 
      println(d); 
   } 
}
```

从上面的程序中，我们可以看到，我们没有将各个变量声明为 `Integer`、`float`、`double` 或 `String`，即使它们包含这些类型的值。

当我们运行上面的程序时，我们将得到以下结果：

```text
100
100.10
100.101
HelloWorld
```

可选类型在开发过程中可能是一个强大的实用程序，但在开发的后期阶段，当代码变得过于庞大和复杂时，可能会导致可维护性问题。

为了掌握如何在 `Groovy` 中使用可选类型而不让代码库陷入难以维护的混乱，最好在应用程序中采用“鸭子类型”的理念。

如果我们使用鸭子类型重写上面的代码，它看起来会像下面给出的那样。变量名称的命名通常与其所代表的类型相似，这使得代码更易于理解。

```groovy
class Example { 
   static void main(String[] args) { 
      // Example of an Integer using def 
      def aint = 100; 
      println(aint);

      // Example of an float using def 
      def bfloat = 100.10; 
      println(bfloat);

      // Example of an Double using def 
      def cDouble = 100.101; 
      println(cDouble);

      // Example of an String using def 
      def dString = "HelloWorld"; 
      println(dString); 
   } 
}
```