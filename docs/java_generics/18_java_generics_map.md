# Java 泛型 - 地图

* * *

Java 在 Map 接口中提供了通用支持。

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

[*现场演示*](http://tpcg.io/plbX0U) *```
package com.tutorialspoint;

import java.util.HashMap;
import java.util.Iterator;
import java.util.Map;

public class GenericsTester {
   public static void main(String[] args) {

      Map<Integer,Integer> integerMap 
         = new HashMap<Integer,Integer>();

      integerMap.put(1, 10);
      integerMap.put(2, 11);

      Map<String,String> stringMap = new HashMap<String,String>();

      stringMap.put("1", "Hello World");
      stringMap.put("2","Hi World");

      System.out.printf("Integer Value :%d\n", integerMap.get(1));
      System.out.printf("String Value :%s\n", stringMap.get("1"));

      // iterate keys.
      Iterator<Integer> integerIterator   = integerMap.keySet().iterator();

      while(integerIterator.hasNext()) {
         System.out.printf("Integer Value :%d\n", integerIterator.next());
      }

      // iterate values.
      Iterator<String> stringIterator   = stringMap.values().iterator();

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
Integer Value :1
Integer Value :2
String Value :Hello World
String Value :Hi World

```*