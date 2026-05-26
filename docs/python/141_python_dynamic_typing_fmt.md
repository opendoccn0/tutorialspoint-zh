# Python - 动态类型

Python 语言的一个突出特点是它是一种动态类型语言。基于编译器的语言C/C++、Java等都是静态类型的。让我们尝试了解静态类型和动态类型之间的区别。

## 静态类型语言

在静态类型语言中，每个变量及其数据类型必须在赋值之前声明。编译器不接受任何其他类型的值，并且会引发编译时错误。

让我们看一下 Java 程序的以下片段：

```java
public class MyClass {
   public static void main(String args[]) {
      int var;
      var="Hello";

      System.out.println("Value of var = " + var);
   }
}
```

这里，`var`被声明为整型变量。当我们尝试为其分配一个字符串值时，编译器会给出以下错误消息：

```
/MyClass.java:4: error: incompatible types: String cannot be converted to int
   x="Hello";
     ^
1 error
```

## 动态类型语言

Python 中的变量只是一个标签，或者是对存储在内存中的对象的引用，而不是命名的内存位置。因此，不需要事先声明类型。因为它只是一个标签，所以可以将其放在另一个对象上，该对象可以是任何类型。

在Java中，变量的类型决定了它可以存储什么，不可以存储什么。在 Python 中则相反。这里，数据（即对象）的类型决定了变量的类型。首先，让我们在变量中存储一个字符串以检查其类型。

```python
>>> var="Hello"
>>> print ("id of var is ", id(var))
id of var is 2822590451184
>>> print ("type of var is ", type(var))
type of var is <class 'str'>
```

所以，`var`是字符串类型。然而，它并不是永久绑定的。这只是一个标签；并且可以分配给任何其他类型的对象，例如浮点数，它将使用不同的`id()`存储：

```python
>>> var=25.50
>>> print ("id of var is ", id(var))
id of var is 2822589562256
>>> print ("type of var is ", type(var))
type of var is <class 'float'>
```

或一个元组。`var`标签现在位于不同的对象上。

```python
>>> var=(10,20,30)
>>> print ("id of var is ", id(var))
id of var is 2822592028992
>>> print ("type of var is ", type(var))
type of var is <class 'tuple'>
```

我们可以看到，每次引用一个新对象时，`var`的类型都会发生变化。这就是为什么 Python 是一种动态类型语言。

## 总结

与 C/C++ 和 Java 相比，Python 的动态类型特性使其更加灵活。但是，它很容易出现运行时错误，因此程序员必须小心。