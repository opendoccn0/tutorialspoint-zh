# JavaTuples - 八位字节类

## 介绍

`org.javatuples.Octet`类表示具有八个元素的`Tuple`。

## 类别声明

以下是`org.javatuples.Octet`类的声明：

```java
public final class Octet<A, B, C, D, E, F, G, H>
   extends Tuple
      implements IValue0<A>, IValue1<B>, 
         IValue2<C>, IValue3<D>, IValue4<E>,
            IValue5<F>, IValue6<G>, IValue7<H>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `Octet(A value0, B value1, C value2, D value3, E value4, F value5, G value6, H value7)` <br> 这将创建一个八位元组。 |

## 类方法

类似地，`setAt1()`到`setAt7()`设置索引1处的值，依此类推。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `Ennead add(Unit tuple)` <br> 此方法返回一个`Ennead`元组。类似地，还可以使用其他添加元组的方法，例如`add(Pair tuple)`返回`Decade`。 |
| 2 | `Ennead add(X0 value)` <br> 此方法向元组添加一个值并返回一个`Ennead`元组。类似地，可以使用其他方法来添加值，例如`add(X0 value0, X1 value1)`返回`Decade`。 |
| 3 | `Ennead addAt0(Unit value)` <br> 此方法在索引0处添加一个`Unit`元组并返回一个`Ennead`元组。类似地，可以使用其他添加元组的方法，例如`addAt0(Pair value)`返回`Decade`。其他类似的方法有`addAt1(Unit value)`，它在索引1处添加一个`Unit`，并且具有类似的方法，直到`addAt7(Pair)`。 |
| 4 | `Ennead addAt0(X0 value)` <br> 此方法在索引0处添加一个值并返回一个`Ennead`元组。类似地，还可以使用其他方法来添加值，例如`addAt0(X0 value0, X1 value1)`返回`Decade`。其他类似的方法有`addAt1(X0 value)`，它在索引1处添加一个值，并且具有类似的方法，直到带有两个参数的`addAt7()`。 |
| 5 | `static <X> Octet<X,X,X,X,X,X,X,X> fromArray(X[] array)` <br> 从数组创建元组。 |
| 6 | `static <X> Octet<X,X,X,X,X,X,X,X> fromCollection(Collection<X> collection)` <br> 从集合创建元组。 |
| 7 | `static <X> Octet<X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable)` <br> 从可迭代创建元组。 |
| 8 | `static <X> Octet<X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable, int index)` <br> 从指定索引开始，从可迭代创建元组。 |
| 9 | `int getSize()` <br> 返回元组的大小。 |
| 10 | `A getValue0()` <br> 返回索引0处元组的值。同样，`getValue1()`到`getValue7()`返回索引1到7处的值，依此类推。 |
| 11 | `Septet<B,C,D,E,F,G,H> removeFrom0()` <br> 删除索引0处元组的值后返回元组。类似地，`removeFrom1()`到`removeFrom7()`在删除索引1到7处元组的值后返回元组，依此类推。 |
| 12 | `<X> Octet<X,B,C,D,E,F,G,H> setAt0(X value)` <br> 将元组在索引0处的值设置为给定值。 |
| 13 | `static <A,B,C,D,E,F,G,H> Octet<A,B,C,D,E,F,G,H> with(A value0, B value1, C value2, D value3, E value4, F value5, G value6, H value7)` <br> 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法：
* `org.javatuples.Tuple`
* `Object`

## 例子

让我们看看`Octet`类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的java类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Ennead;
import org.javatuples.Octet;
import org.javatuples.Septet;
public class TupleTester {
   public static void main(String args[]){
      Octet<Integer, Integer, Integer, Integer, Integer,Integer,Integer,Integer>
      octet = Octet.with(5, 6, 7,8,9,10,11,12);
      System.out.println(octet);
      boolean isPresent = octet.contains(5);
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
      Ennead<Integer, Integer, Integer, Integer, Integer, Integer, Integer, Integer, String>
      ennead = octet.add("Test");
      System.out.println(ennead);
      Integer value = octet.getValue0();
      System.out.println(value);
      Septet<Integer, Integer, Integer, Integer,Integer, Integer,Integer>
      septet = octet.removeFrom0();
      System.out.println(septet);
      Octet<Integer, Integer, Integer, Integer, Integer,Integer, Integer, Integer> 
      octet1 = Octet.fromCollection(list);   
      System.out.println(octet1);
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
[5, 6, 7, 8, 9, 10, 11, 12]
5 is present: true
[5, 6, 7, 8, 9, 10, 11, 12, Test]
[6, 7, 8, 9, 10, 11, 12]
[1, 2, 3, 4, 5, 6, 7, 8]
```