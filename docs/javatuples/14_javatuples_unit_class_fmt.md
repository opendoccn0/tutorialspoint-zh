# JavaTuples - 单元类

## 介绍

`org.javatuples.Unit`类表示具有单个元素的元组。

## 类声明

以下是`org.javatuples.Unit`类的声明-

```
public final class Unit<A>
   extends Tuple
      implements IValue0<A>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `Unit(A value0)` 这将创建一个单元元组。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `add(Unit tuple)` 该方法返回一个 Pair 元组。类似地，可以使用其他添加元组的方法，例如 `add(Pair tuple)` 返回 Triplet，而 `upto add(Ennead tuple)` 返回 Decade 元组。 |
| 2 | `add(X0 value)` 此方法向元组添加一个值并返回一个 Pair 元组。类似地，还可以使用其他方法来添加值，例如 `add(X0 value0, X1 value1)` 返回 Triplet 等等，直到 `add()` 具有九个参数。 |
| 3 | `addAt0(Unit value)` 此方法在索引 0 处添加一个 Unit 元组并返回一个 Pair 元组。类似地，可以使用其他添加元组的方法，例如 `addAt0(Pair value)` 返回 Triplet 等等，直到 `addAt0(Ennead)`。其他类似的方法有 `addAt1(Unit value)`，它在索引 0 处添加一个单位，并且具有与 `addAt1(Ennead)` 类似的方法。 |
| 4 | `addAt0(X0 value)` 此方法在索引 0 处添加一个值并返回一个 Pair 元组。类似地，还可以使用其他方法来添加值，例如 `addAt0(X0 value0, X1 value1)` 返回三元组，依此类推，直到 `addAt0()` 具有九个参数。其他类似的方法有 `addAt1(X0 value)`，它在索引 0 处添加一个值，并且具有与具有九个参数的 `addAt1()` 类似的方法。 |
| 5 | `static <X> Unit<X> fromArray(X[] array)` 从数组创建元组。 |
| 6 | `static <X> Unit<X> fromCollection(Collection<X> collection)` 从集合创建元组。 |
| 7 | `static <X> Unit<X> fromIterable(Iterable<X> iterable)` 从可迭代创建元组。 |
| 8 | `static <X> Unit<X> fromIterable(Iterable<X> iterable, int index)` 从指定索引开始，从可迭代创建元组。 |
| 9 | `int getSize()` 返回元组的大小。 |
| 10 | `A getValue0()` 返回元组的值。 |
| 11 | `<X> Unit<X> setAt0(X value)` 设置元组的值。 |
| 12 | `static <A> Unit<A> with(A value0)` 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法 -
* `org.javatuples.Tuple`
* `Object`

## 例子

让我们看看单元类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Pair;
import org.javatuples.Unit;
public class TupleTester {
   public static void main(String args[]){
      Unit<Integer> unit = Unit.with(5);
      System.out.println(unit);
      boolean isPresent = unit.contains(5);
      System.out.println("5 is present: " + isPresent);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      Pair<Integer, String> pair = unit.add("Test");
      System.out.println(pair);
      Integer value = unit.getValue0();
      System.out.println(value);
      Unit<Integer> unit1 = Unit.fromCollection(list);   
      System.out.println(unit1);
   }
}
```

**验证结果**

使用`javac`编译器编译类，如下所示 -

```
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行 TupleTester 查看结果 -

```
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

## 输出

验证输出

```
[5]
5 is present: true
[5, Test]
[1]
```