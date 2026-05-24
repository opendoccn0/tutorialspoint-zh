# Java 泛型 - 类型推断

* * *

类型推断代表 Java 编译器查看方法调用及其相应声明以检查和确定类型参数的能力。推理算法检查参数的类型，如果可用，则返回分配的类型。推理算法尝试找到可以满足所有类型参数的特定类型。

如果不使用类型推断，编译器会生成未经检查的转换警告。

## 句法

```
Box<Integer> integerBox = new Box<>();

```

在哪里

*   **Box** - Box 是一个通用类。

*   **<>** - 菱形运算符表示类型推断。

## 描述

使用菱形运算符，编译器确定参数的类型。该运算符从 Java SE 7 版本开始可用。

## 例子

使用您选择的任何编辑器创建以下 java 程序。

*泛型测试器.java*

[*现场演示*](http://tpcg.io/oZyHFS) *```
package com.tutorialspoint;

public class GenericsTester {
   public static void main(String[] args) {
      //type inference   
      Box<Integer> integerBox = new Box<>();
      //unchecked conversion warning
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