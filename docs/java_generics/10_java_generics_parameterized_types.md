# Java 泛型 - 参数化类型

* * *

泛型类可以具有参数化类型，其中类型参数可以用参数化类型替换。以下示例将展示上述概念。

## 例子

使用您选择的任何编辑器创建以下 java 程序。

*泛型测试器.java*

[*现场演示*](http://tpcg.io/1FeOGz) *```
package com.tutorialspoint;

import java.util.ArrayList;
import java.util.List;

public class GenericsTester {
   public static void main(String[] args) {
      Box<Integer, List<String>> box
         = new Box<Integer, List<String>>();

      List<String> messages = new ArrayList<String>();

      messages.add("Hi");
      messages.add("Hello");
      messages.add("Bye");      

      box.add(Integer.valueOf(10),messages);
      System.out.printf("Integer Value :%d\n", box.getFirst());
      System.out.printf("String Value :%s\n", box.getSecond());

   }
}

class Box<T, S> {
   private T t;
   private S s;

   public void add(T t, S s) {
      this.t = t;
      this.s = s;
   }

   public T getFirst() {
      return t;
   } 

   public S getSecond() {
      return s;
   } 
}

```

这将产生以下结果。

## 输出

```
Integer Value :10
String Value :[Hi, Hello, Bye]

```*