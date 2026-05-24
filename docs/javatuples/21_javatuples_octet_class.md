# JavaTuples - 八位字节类

* * *

## 介绍

org.javatuples.Octet类表示具有八个元素**的**Tuple。

## 类别声明

**以下是org.javatuples.Octet**类的声明-

```
public final class Octet<A, B, C, D, E, F, G, H>
   extends Tuple
      implements IValue0<A>, IValue1<B>, 
         IValue2<C>, IValue3<D>, IValue4<E>,
            IValue5<F>, IValue6<G>, IValue7<H>

```

## 类构造函数

| 先生。 | 构造函数及描述 |
| 1 | **八位组(A值0、B值1、C值2、D值3、E值4、F值5、G值6、H值7)**这将创建一个八位元组。 |

## 类方法

类似地，setAt1() 到 setAt7() 设置索引 1 处的值，依此类推。

| 先生。 | 方法及说明 |
| 1 | **Ennead add(单位元组)**此方法返回一个 Ennead 元组。类似地，还可以使用其他添加元组的方法，例如 add(Pair tuple) 返回 Decade。 |
| 2 | **九角相加(X0值)**此方法向元组添加一个值并返回一个 Ennead 元组。类似地，可以使用其他方法来添加值，例如 add(X0 value0, X1 value1) 返回 Decade。 |
| 3 | **Ennead addAt0(单位值)**此方法在索引 0 处添加一个 Unit 元组并返回一个 Ennead 元组。类似地，可以使用其他添加元组的方法，例如 addAt0(Pair value) 返回 Decade。其他类似的方法有 addAt1(Unit value)，它在索引 0 处添加一个单位，并且具有类似的方法，直到 addAt7(Pair)。 |
| 4 | **Ennead addAt0(X0值)**此方法在索引 0 处添加一个值并返回一个 Ennead 元组。类似地，还可以使用其他方法来添加值，例如 addAt0(X0 value0, X1 value1) 返回 Decade。其他类似的方法有 addAt1(X0 value)，它在索引 0 处添加一个值，并且具有类似的方法，直到带有两个参数的 addAt7()。 |
| 5 | **静态 <X> 八位字节<X,X,X,X,X,X,X,X> fromArray(X[] array)**从数组创建元组。 |
| 6 | **静态 <X> 八位字节 <X,X,X,X,X,X,X,X> fromCollection(Collection<X> 集合)**从集合创建元组。 |
| 7 | **static <X> Octet<X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable)**从可迭代创建元组。 |
| 8 | **static <X> Octet<X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable, int index)**从指定索引开始，从可迭代创建元组。 |
| 9 | **int getSize()**返回元组的大小。 |
| 10 | **一个 getValue0()**返回索引 0 处元组的值。同样，getValue1() 到 getValue7() 返回索引 1 处的值，依此类推。 |
| 11 | **七重奏 <B,C,D,E,F,G,H> removeFrom0()**删除索引 0 处元组的值后返回元组。类似地，removeFrom1() 到removeFrom7() 在删除索引1 处元组的值后返回元组，依此类推。 |
| 12 | **<X> 八位字节<X,B,C,D,E,F,G,H> setAt0(X 值)**将元组的值设置为索引 0。 |
| 13 | **静态 <A> 八位字节 <A,B,C,D,E,F,G,H> with(A 值 0, B 值 1, C 值 2, D 值 3, E 值 4, F 值 5, G 值 6, H 值 7)**使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法 -

*   org.javatuples.Tuple

*   目的

## 例子

让我们看看 Octet Class 的实际应用。在这里我们将看到如何使用各种方法。

**在C:\>JavaTuples**中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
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

**使用javac**编译器编译类，如下所示 -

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
[5, 6, 7, 8, 9, 10, 11, 12]
5 is present: true
[5, 6, 7, 8, 9, 10, 11, 12, Test]
5
[6, 7, 8, 9, 10, 11, 12]
[1, 2, 3, 4, 5, 6, 7, 8]

```