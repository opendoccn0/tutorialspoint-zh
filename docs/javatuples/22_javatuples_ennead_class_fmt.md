# JavaTuples - Ennead 类

## 介绍

`org.javatuples.Ennead`类表示具有九个元素的`Tuple`。

## 类别声明

以下是`org.javatuples.Ennead`类的声明：

```java
public final class Ennead<A, B, C, D, E, F, G, H, I>
   extends Tuple
      implements IValue0<A>, IValue1<B>, 
         IValue2<C>, IValue3<D>, IValue4<E>,
            IValue5<F>, IValue6<G>, IValue7<H>,
               IValue8<I>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `Ennead(A value0, B value1, C value2, D value3, E value4, F value5, G value6, H value7, I value8)` 这将创建一个 Ennead 元组。 |

## 类方法

类似地，`setAt1()`到`setAt8()`设置索引 1 处的值，依此类推。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `add(Unit tuple)` 此方法返回一个 Decade 元组。 |
| 2 | `add(X0 value)` 此方法向元组添加一个值并返回一个 Decade 元组。 |
| 3 | `addAt0(Unit value)` 此方法在索引 0 处添加一个 Unit 元组并返回一个 Decade 元组。其他类似的方法有`addAt1(Unit value)`，它在索引 0 处添加一个单位，并且具有类似的方法，直到`addAt8(Unit)`。 |
| 4 | `addAt0(X0 value)` 此方法在索引 0 处添加一个值并返回一个 Decade 元组。其他类似的方法有`addAt1(X0 value)`，它在索引 0 处添加一个值，并且具有与带有一个参数的`addAt8()`类似的方法。 |
| 5 | `static <X> Ennead<X,X,X,X,X,X,X,X,X> fromArray(X[] array)` 从数组创建元组。 |
| 6 | `static <X> Ennead<X,X,X,X,X,X,X,X,X> fromCollection(Collection<X> collection)` 从集合创建元组。 |
| 7 | `static <X> Ennead<X,X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable)` 从可迭代创建元组。 |
| 8 | `static <X> Ennead<X,X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable, int index)` 从指定索引开始，从可迭代创建元组。 |
| 9 | `int getSize()` 返回元组的大小。 |
| 10 | `A getValue0()` 返回索引 0 处元组的值。同样，`getValue1()`到`getValue8()`返回索引 1 处的值，依此类推。 |
| 11 | `Octet<B,C,D,E,F,G,H,I> removeFrom0()` 删除索引 0 处元组的值后返回元组。类似地，`removeFrom1()`到`removeFrom8()`在删除索引1 处元组的值后返回元组，依此类推。 |
| 12 | `<X> Ennead<X,B,C,D,E,F,G,H,I> setAt0(X value)` 将元组的值设置为索引 0。 |
| 13 | `static <A> Ennead<A,B,C,D,E,F,G,H,I> with(A value0, B value1, C value2, D value3, E value4, F value5, G value6, H value7, I value8)` 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法：
* `org.javatuples.Tuple`
* `Object`

## 例子

让我们看看`Ennead`类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的 java 类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;

import java.util.ArrayList;
import java.util.List;
import org.javatuples.Decade;
import org.javatuples.Ennead;
import org.javatuples.Octet;
public class TupleTester {
   public static void main(String args[]){
      Ennead<Integer, Integer, Integer, Integer, Integer,
         Integer,Integer,Integer, Integer> 
      ennead = Ennead.with(5, 6, 7,8,9,10,11,12,13);
      System.out.println(ennead);
      boolean isPresent = ennead.contains(5);
      System.out.println("5 is present: " + isPresent);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      list.add(3);
      list.add(4);
      list.add(5);
      list.add(6);
      list.add(7);
      list.add(8);
      list.add(9);
      Decade<Integer, Integer, Integer, Integer, Integer, 
         Integer, Integer, Integer, Integer, String> decade = ennead.add("Test");
      System.out.println(decade);
      Integer value = ennead.getValue0();
      System.out.println(value);
      Octet<Integer, Integer, Integer, Integer,Integer, 
         Integer,Integer, Integer> octet = ennead.removeFrom0();
      System.out.println(octet);
      Ennead<Integer, Integer, Integer, Integer, Integer,
         Integer, Integer, Integer,Integer> ennead1 = Ennead.fromCollection(list);   
      System.out.println(ennead1);
   }
}
```

**验证结果**

使用`javac`编译器编译类，如下所示：

```shell
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行`TupleTester`查看结果：

```shell
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

## 输出

验证输出：

```
[5, 6, 7, 8, 9, 10, 11, 12, 13]
5 is present: true
[5, 6, 7, 8, 9, 10, 11, 12, 13, Test]
[6, 7, 8, 9, 10, 11, 12, 13]
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```