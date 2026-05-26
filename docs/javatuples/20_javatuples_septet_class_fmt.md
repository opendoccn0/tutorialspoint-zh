# JavaTuples - 七重奏类

## 介绍

`org.javatuples.Septet`类表示具有七个元素的`Tuple`。

## 类别声明

以下是`org.javatuples.Septet`类的声明-

```
public final class Septet<A, B, C, D, E, F, G>
   extends Tuple
      implements IValue0<A>, IValue1<B>, 
         IValue2<C>, IValue3<D>, IValue4<E>,
            IValue5<F>, IValue6<G>
```

## 类构造函数

| 先生。 | 构造函数及描述 |
| :--- | :--- |
| 1 | `Septet(A value0, B value1, C value2, D value3, E value4, F value5, G value6)` 这将创建一个七元组。 |

## 类方法

类似地，`setAt1()`到`setAt6()`设置索引1处的值，依此类推。

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | `add(Unit tuple)` 此方法返回一个八位字节元组。类似地，可以使用其他添加元组的方法，例如`add(Pair tuple)`返回`Ennead`，直到`add(Triplet tuple)`返回`Decade`元组。 |
| 2 | `add(X0 value)` 此方法向元组添加一个值并返回一个八位字节元组。类似地，还可以使用其他方法来添加值，例如`add(X0 value0, X1 value1)`返回`Ennead`等等，直到带有三个参数的`add()`。 |
| 3 | `addAt0(Unit value)` 此方法在索引0处添加一个`Unit`元组并返回一个`Octet`元组。类似地，可以使用其他添加元组的方法，例如`addAt0(Pair value)`返回`Ennead`等等，直到`addAt0(Triplet)`。其他类似的方法有`addAt1(Unit value)`，它在索引0处添加一个单位，并且具有类似的方法，直到`addAt6(Triplet)`。 |
| 4 | `addAt0(X0 value)` 此方法在索引0处添加一个值并返回一个八位字节元组。类似地，可以使用其他添加值的方法，例如`addAt0(X0 value0, X1 value1)`返回`Ennead`等，直到带有三个参数的`addAt0()`。其他类似的方法有`addAt1(X0 value)`，它在索引0处添加一个值，并且具有类似的方法，最多具有三个参数的`addAt6()`。 |
| 5 | `static <X> Septet<X,X,X,X,X,X,X> fromArray(X[] array)` 从数组创建元组。 |
| 6 | `static <X> Septet<X,X,X,X,X,X,X> fromCollection(Collection<X> collection)` 从集合创建元组。 |
| 7 | `static <X> Septet<X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable)` 从可迭代创建元组。 |
| 8 | `static <X> Septet<X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable, int index)` 从指定索引开始，从可迭代创建元组。 |
| 9 | `int getSize()` 返回元组的大小。 |
| 10 | `A getValue0()` 返回索引0处元组的值。同样，`getValue1()`到`getValue6()`返回索引1处的值，依此类推。 |
| 11 | `Sextet<B,C,D,E,F,G> removeFrom0()` 删除索引0处元组的值后返回元组。类似地，`removeFrom1()`到`removeFrom6()`在删除索引1处元组的值后返回元组，依此类推。 |
| 12 | `<X> Septet<X,B,C,D,E,F,G> setAt0(X value)` 将元组的值设置为索引0。 |
| 13 | `static <A> Septet<A,B,C,D,E,F,G> with(A value0, B value1, C value2, D value3, E value4, F value5, G value6)` 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法 -
* `org.javatuples.Tuple`
* `Object`

## 例子

让我们看看七重奏班的实际情况。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的java类文件。

*文件：`TupleTester.java`*

```
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Septet;
import org.javatuples.Sextet;
import org.javatuples.Octet;
public class TupleTester {
   public static void main(String args[]){
      Septet<Integer, Integer, Integer, Integer, Integer,Integer,Integer> septet 
         = Septet.with(5, 6, 7,8,9,10,11);
      System.out.println(septet);
      boolean isPresent = septet.contains(5);
      System.out.println("5 is present: " + isPresent);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      list.add(3);
      list.add(4);
      list.add(5);
      list.add(6);
      list.add(7);
      Octet<Integer, Integer, Integer, Integer, Integer, Integer, Integer, String> octet 
         = septet.add("Test");
      System.out.println(octet);
      Integer value = septet.getValue0();
      System.out.println(value);
      Sextet<Integer, Integer, Integer, Integer,Integer, Integer> sextet 
         = septet.removeFrom0();
      System.out.println(sextet);
      Septet<Integer, Integer, Integer, Integer, Integer,Integer, Integer> septet1 
         = Septet.fromCollection(list);   
      System.out.println(septet1);
   }
}
```

## 验证结果

使用`javac`编译器编译类，如下所示 -

```
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行`TupleTester`查看结果 -

```
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

## 输出

验证输出

```
[5, 6, 7, 8, 9, 10, 11]
5 is present: true
[5, 6, 7, 8, 9, 10, 11, Test]
[6, 7, 8, 9, 10, 11]
[1, 2, 3, 4, 5, 6, 7]
```