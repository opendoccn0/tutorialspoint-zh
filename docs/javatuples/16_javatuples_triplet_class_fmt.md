# JavaTuples - 三元组类

## 介绍

`org.javatuples.Triplet`类表示具有三个元素的`Tuple`。

## 类别声明

以下是`org.javatuples.Triplet`类的声明：

```java
public final class Triplet<A,B,C>
   extends Tuple
      implements IValue0<A>, IValue1<B>, IValue2<C>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | **`Triplet(A value0, B value1, C value2)`** 这将创建一个三元组。 |

## 类方法

类似地，`setAt1()`到`setAt2()`设置索引1处的值，依此类推。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | **`add(Unit tuple)`** 此方法返回一个四方元组。类似地，可以使用其他添加元组的方法，例如`add(Pair tuple)`返回`Quintet`，而`upto add(Septet tuple)`返回`Decade`元组。 |
| 2 | **`add(X0 value)`** 此方法向元组添加一个值并返回一个`Quartet`元组。类似地，还可以使用其他方法来添加值，例如`add(X0 value0, X1 value1)`返回`Quintet`等等，直到`add()`具有七个参数。 |
| 3 | **`addAt0(Unit value)`** 此方法在索引0处添加一个`Unit`元组并返回一个`Quartet`元组。类似地，可以使用其他添加元组的方法，例如`addAt0(Pair value)`返回`Quintet`等等，直到`addAt0(Septet)`。其他类似的方法有`addAt1(Unit value)`，它在索引0处添加一个单位，并且在`addAt2(Septet)`之前具有类似的方法。 |
| 4 | **`addAt0(X0 value)`** 此方法在索引0处添加一个值并返回一个`Quartet`元组。类似地，还可以使用其他方法来添加值，例如`addAt0(X0 value0, X1 value1)`返回`Quintet`等等，直到`addAt0()`具有七个参数。其他类似的方法有`addAt1(X0 value)`，它在索引0处添加一个值，并且具有与具有七个参数的`addAt2()`类似的方法。 |
| 5 | **`static <X> Triplet<X,X,X> fromArray(X[] array)`** 从数组创建元组。 |
| 6 | **`static <X> Triplet<X,X,X> fromCollection(Collection<X> collection)`** 从集合创建元组。 |
| 7 | **`static <X> Triplet<X,X,X> fromIterable(Iterable<X> iterable)`** 从可迭代创建元组。 |
| 8 | **`static <X> Triplet<X,X,X> fromIterable(Iterable<X> iterable, int index)`** 从指定索引开始，从可迭代创建元组。 |
| 9 | **`int getSize()`** 返回元组的大小。 |
| 10 | **`A getValue0()`** 返回索引0处元组的值。同样，`getValue1()`到`getValue2()`返回索引1处的值，依此类推。 |
| 11 | **`Pair<B,C> removeFrom0()`** 删除索引0处元组的值后返回元组。类似地，`removeFrom1()`到`removeFrom2()`在删除索引1处元组的值后返回元组，依此类推。 |
| 12 | **`<X> Triplet<X,B,C> setAt0(X value)`** 将元组的值设置为索引0。 |
| 13 | **`static <A> Triplet<A,B,C> with(A value0, B value1, C value2)`** 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法：

* `org.javatuples.Tuple`
* `Object`

## 例子

让我们看看`Triplet`类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的java类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Pair;
import org.javatuples.Quartet;
import org.javatuples.Triplet;

public class TupleTester {
   public static void main(String args[]){
      Triplet<Integer, Integer, Integer> triplet = Triplet.with(5, 6, 7);
      System.out.println(triplet);
      boolean isPresent = triplet.contains(5);
      System.out.println("5 is present: " + isPresent);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      list.add(3);
      Quartet<Integer, Integer, Integer, String> quartet = triplet.add("Test");
      System.out.println(quartet);
      Integer value = triplet.getValue0();
      System.out.println(value);
      Pair<Integer, Integer> pair = triplet.removeFrom0();
      System.out.println(pair);
      Triplet<Integer, Integer, Integer> triplet1 = 
         Triplet.fromCollection(list);   
      System.out.println(triplet1);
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
[5, 6, 7]
5 is present: true
[5, 6, 7, Test]

[6, 7]
[1, 2, 3]
```