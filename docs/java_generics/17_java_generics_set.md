# Java 泛型 - 设置

* * *

Java 在 Set 接口中提供了泛型支持。

## 句法

```
Set<T> set = new HashSet<T>();

```

在哪里

*   **set** - Set 接口的对象。

*   **T** - 在集合声明期间传递的泛型类型参数。

## 描述

T 是传递给泛型接口 Set 及其实现类 HashSet 的类型参数。

## 例子

使用您选择的任何编辑器创建以下 java 程序。

[*现场演示*](http://tpcg.io/LZksae) *```
package com.tutorialspoint;

import java.util.HashSet;
import java.util.Iterator;
import java.util.Set;

public class GenericsTester {
   public static void main(String[] args) {

      Set<Integer> integerSet = new HashSet<Integer>();

      integerSet.add(Integer.valueOf(10));
      integerSet.add(Integer.valueOf(11));

      Set<String> stringSet = new HashSet<String>();

      stringSet.add("Hello World");
      stringSet.add("Hi World");

      for(Integer data: integerSet) {
         System.out.printf("Integer Value :%d\n", data);
      }

      Iterator<String> stringIterator = stringSet.iterator();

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
Integer Value :11
String Value :Hello World
String Value :Hi World

```*