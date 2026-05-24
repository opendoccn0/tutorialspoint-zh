# Java 泛型 - 列表

* * *

Java在List接口中提供了通用支持。

## 句法

```
List<T> list = new ArrayList<T>();

```

在哪里

*   **list** - List 接口的对象。

*   **T** - 列表声明期间传递的泛型类型参数。

## 描述

T 是传递给泛型接口 List 及其实现类 ArrayList 的类型参数。

## 例子

使用您选择的任何编辑器创建以下 java 程序。

[*现场演示*](http://tpcg.io/pvGxKe) *```
package com.tutorialspoint;

import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;

public class GenericsTester {
   public static void main(String[] args) {

      List<Integer> integerList = new ArrayList<Integer>();

      integerList.add(Integer.valueOf(10));
      integerList.add(Integer.valueOf(11));

      List<String> stringList = new ArrayList<String>();

      stringList.add("Hello World");
      stringList.add("Hi World");

      System.out.printf("Integer Value :%d\n", integerList.get(0));
      System.out.printf("String Value :%s\n", stringList.get(0));

      for(Integer data: integerList) {
         System.out.printf("Integer Value :%d\n", data);
      }

      Iterator<String> stringIterator = stringList.iterator();

      while(stringIterator.hasNext()) {
         System.out.printf("String Value :%s\n", stringIterator.next());
      }
   }  
}

```

这将产生以下结果 -

## 输出

```
Integer Value :10
String Value :Hello World
Integer Value :10
Integer Value :11
String Value :Hello World
String Value :Hi World

```*