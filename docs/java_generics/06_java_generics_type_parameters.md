# 类型参数命名约定

* * *

按照惯例，类型参数名称被命名为单个大写字母，以便可以轻松地将类型参数与普通的类或接口名称区分开。以下是常用类型参数名称的列表 -

*   **E** - Element，主要由 Java Collections 框架使用。

*   **K** - Key，主要用于表示map的key的参数类型。

*   **V** - Value，主要用于表示map的value的参数类型。

*   **N** - 数字，主要用于表示数字。

*   **T** - 类型，主要用于表示第一个泛型类型参数。

*   **S** - 类型，主要用于表示第二个泛型类型参数。

*   **U** - 类型，主要用于表示第三个泛型类型参数。

*   **V** - 类型，主要用于表示第四个泛型类型参数。

以下示例将展示上述概念。

## 例子

使用您选择的任何编辑器创建以下 java 程序。

*泛型测试器.java*

[*现场演示*](http://tpcg.io/W3suL5) *```
package com.tutorialspoint;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class GenericsTester {
   public static void main(String[] args) {
      Box<Integer, String> box = new Box<Integer, String>();
      box.add(Integer.valueOf(10),"Hello World");
      System.out.printf("Integer Value :%d\n", box.getFirst());
      System.out.printf("String Value :%s\n", box.getSecond());

      Pair<String, Integer> pair = new Pair<String, Integer>(); 
      pair.addKeyValue("1", Integer.valueOf(10));
      System.out.printf("(Pair)Integer Value :%d\n", pair.getValue("1"));

      CustomList<Box> list = new CustomList<Box>();
      list.addItem(box);
      System.out.printf("(CustomList)Integer Value :%d\n", list.getItem(0).getFirst());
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

class Pair<K,V>{
   private Map<K,V> map = new HashMap<K,V>();

   public void addKeyValue(K key, V value) {
      map.put(key, value);
   }

   public V getValue(K key) {
      return map.get(key);
   }
}

class CustomList<E>{
   private List<E> list = new ArrayList<E>();

   public void addItem(E value) {
      list.add(value);
   }

   public E getItem(int index) {
      return list.get(index);
   }
}

```

这将产生以下结果。

## 输出

```
Integer Value :10
String Value :Hello World
(Pair)Integer Value :10
(CustomList)Integer Value :10

```*