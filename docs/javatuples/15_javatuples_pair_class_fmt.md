# JavaTuples - Pair 类

## 介绍

`org.javatuples.Pair`类表示具有两个元素的`Tuple`。

## 类别声明

以下是`org.javatuples.Pair`类的声明：

```java
public final class Pair<A,B>
   extends Tuple
      implements IValue0<A>, IValue1<B>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `Pair(A value0, B value1)` - 这将创建一个对元组。 |

## 类方法

类似地，`setAt1()`设置索引1处的值。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `add(Unit tuple)` - 该方法返回一个三元组。类似地，还可以使用其他添加元组的方法，例如`add(Pair tuple)`返回`Quartet`，而`upto add(Octet tuple)`返回`Decade`元组。 |
| 2 | `add(X0 value)` - 此方法向元组添加一个值并返回一个`Triplet`元组。类似地，还可以使用其他方法来添加值，例如`add(X0 value0, X1 value1)`返回`Quartet`等等，直到带有八个参数的`add()`。 |
| 3 | `addAt0(Unit value)` - 此方法在索引0处添加一个`Unit`元组并返回一个`Triplet`元组。类似地，可以使用其他添加元组的方法，例如`addAt0(Pair value)`返回`Quartet`，依此类推，直到`addAt0(Octet)`。其他类似的方法有`addAt1(Unit value)`，它在索引0处添加一个单位，并且在`addAt2(Octet)`之前具有类似的方法。 |
| 4 | `addAt0(X0 value)` - 此方法在索引0处添加一个值并返回一个`Triplet`元组。类似地，还可以使用其他方法来添加值，例如`addAt0(X0 value0, X1 value1)`返回`Quartet`等，直到`addAt0()`具有八个参数。其他类似的方法有`addAt1(X0 value)`，它在索引0处添加一个值，并且具有与具有八个参数的`addAt2()`类似的方法。 |
| 5 | `static <X> Pair<X,X> fromArray(X[] array)` - 从数组创建元组。 |
| 6 | `static <X> Pair<X,X> fromCollection(Collection<X> collection)` - 从集合创建元组。 |
| 7 | `static <X> Pair<X,X> fromIterable(Iterable<X> iterable)` - 从可迭代创建元组。 |
| 8 | `static <X> Pair<X,X> fromIterable(Iterable<X> iterable, int index)` - 从指定索引开始，从可迭代创建元组。 |
| 9 | `int getSize()` - 返回元组的大小。 |
| 10 | `A getValue0()` - 返回索引0处元组的值。类似地，`getValue1()`返回索引1处的值。 |
| 11 | `Unit<B> removeFrom0()` - 删除索引0处元组的值后返回元组。类似地，`removeFrom1()`在删除索引1处元组的值后返回元组。 |
| 12 | `<X> Pair<X,B> setAt0(X value)` - 将元组的值设置为索引0。 |
| 13 | `static <A,B> Pair<A,B> with(A value0, B value1)` - 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法：
- `org.javatuples.Tuple`
- `Object`

## 例子

让我们看看`Pair`类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的java类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Pair;
import org.javatuples.Triplet;
import org.javatuples.Unit;

public class TupleTester {
   public static void main(String args[]){
      Pair<Integer, Integer> pair = Pair.with(5,6);
      System.out.println(pair);
      boolean isPresent = pair.contains(5);
      System.out.println("5 is present: " + isPresent);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      Triplet<Integer,Integer, String> triplet = pair.add("Test");
      System.out.println(triplet);
      Integer value = pair.getValue0();
      System.out.println(value);
      Unit<Integer> unit = pair.removeFrom0();
      System.out.println(unit);
      Pair<Integer, Integer> pair1 = Pair.fromCollection(list);   
      System.out.println(pair1);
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
[5, 6]
5 is present: true
[5, 6, Test]

[6]
[1, 2]
```