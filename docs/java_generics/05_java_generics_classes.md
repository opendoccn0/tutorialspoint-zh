# Java 泛型 - 类

* * *

泛型类声明看起来像非泛型类声明，只是类名后面跟着类型参数部分。

泛型类的类型参数部分可以有一个或多个用逗号分隔的类型参数。这些类被称为参数化类或参数化类型，因为它们接受一个或多个参数。

## 句法

```
public class Box<T> {
   private T t;
}

```

在哪里

*   **Box** - Box 是一个通用类。

*   **T** - 传递给泛型类的泛型类型参数。它可以接受任何对象。

*   **t** - 泛型类型 T 的实例。

## 描述

T 是传递给泛型类 Box 的类型参数，应在创建 Box 对象时传递。

## 例子

使用您选择的任何编辑器创建以下 java 程序。

*泛型测试器.java*

[*现场演示*](http://tpcg.io/Mwv2Lb) *```
package com.tutorialspoint;

public class GenericsTester {
   public static void main(String[] args) {
      Box<Integer> integerBox = new Box<Integer>();
      Box<String> stringBox = new Box<String>();

      integerBox.add(new Integer(10));
      stringBox.add(new String("Hello World"));

      System.out.printf("Integer Value :%d\n", integerBox.get());
      System.out.printf("String Value :%s\n", stringBox.get());
   }
}

class Box<T> {
   private T t;

   public void add(T t) {
      this.t = t;
   }

   public T get() {
      return t;
   }   
}

```

这将产生以下结果。

## 输出

```
Integer Value :10
String Value :Hello World

```*