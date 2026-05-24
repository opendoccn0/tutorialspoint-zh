# JavaTuples - 六重奏类

* * *

## 介绍

org.javatuples.Sextet类表示具有六个元素**的**元组。

## 类别声明

**以下是org.javatuples.Sextet**类的声明-

```
public final class Sextet<A, B, C, D, E, F>
   extends Tuple
      implements IValue0<A>, IValue1<B>, 
         IValue2<C>, IValue3<D>, IValue4<E>,
            IValue5<F>

```

## 类构造函数

| 先生。 | 构造函数及描述 |
| 1 | **六重奏(A值0、B值1、C值2、D值3、E值4、F值5)**这将创建一个六重奏元组。 |

## 类方法

类似地，setAt1() 到 setAt5() 设置索引 1 处的值，依此类推。

| 先生。 | 方法及说明 |
| 1 | **七元组添加（单位元组）**此方法返回一个 Septet 元组。类似地，可以使用其他添加元组的方法，例如 add(Pair tuple) 返回 Octet，而 upto add(Quartet tuple) 返回 Decade 元组。 |
| 2 | **七位相加(X0值)**此方法向元组添加一个值并返回一个 Septet 元组。类似地，可以使用其他方法来添加值，例如 add(X0 value0, X1 value1) 返回 Octet 等等，直到带有四个参数的 add()。 |
| 3 | **七组addAt0(单位值)**此方法在索引 0 处添加一个 Unit 元组并返回一个 Septet 元组。类似地，可以使用其他添加元组的方法，例如 addAt0(Pair value) 返回 Octet 等等，直到 addAt0(Quartet)。其他类似的方法有 addAt1(Unit value)，它在索引 0 处添加一个单位，并且具有类似的方法，直到 addAt5(Quartet)。 |
| 4 | **七组addAt0(X0值)**此方法在索引 0 处添加一个值并返回一个七元组。类似地，还可以使用其他方法来添加值，例如 addAt0(X0 value0, X1 value1) 返回 Octet 等，直到带有四个参数的 addAt0()。其他类似的方法有 addAt1(X0 value)，它在索引 0 处添加一个值，并且具有类似的方法，直到带有四个参数的 addAt5()。 |
| 5 | **static <X> Sextet<X,X,X,X,X,X> fromArray(X[] array)**从数组创建元组。 |
| 6 | **静态 <X> Sextet<X,X,X,X,X,X> fromCollection(Collection<X> 集合)**从集合创建元组。 |
| 7 | **static <X> Sextet<X,X,X,X,X,X> fromIterable(Iterable<X> iterable)**从可迭代创建元组。 |
| 8 | **static <X> Sextet<X,X,X,X,X,X> fromIterable(Iterable<X> iterable, int index)**从指定索引开始，从可迭代创建元组。 |
| 9 | **int getSize()**返回元组的大小。 |
| 10 | **一个 getValue0()**返回索引 0 处元组的值。同样，getValue1() 到 getValue5() 返回索引 1 处的值，依此类推。 |
| 11 | **五重奏<B,C,D,E,F> removeFrom0()**删除索引 0 处元组的值后返回元组。类似地，removeFrom1() 到removeFrom5() 在删除索引1 处元组的值后返回元组，依此类推。 |
| 12 | **<X> 六重奏<X,B,C,D,E,F> setAt0(X 值)**将元组的值设置为索引 0。 |
| 13 | **静态 <A> 六重奏 <A,B,C,D,E,F> with(A 值 0, B 值 1, C 值 2, D 值 3, E 值 4, F 值 5)**使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法 -

*   org.javatuples.Tuple

*   目的

## 例子

让我们看看六重奏班的实际情况。在这里我们将看到如何使用各种方法。

**在C:\>JavaTuples**中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Quartet;
import org.javatuples.Quintet;
import org.javatuples.Sextet;
import org.javatuples.Septet;
public class TupleTester {
   public static void main(String args[]){
      Sextet<Integer, Integer, Integer, Integer, Integer,Integer> sextet 
         = Sextet.with(5, 6, 7,8,9,10);
      System.out.println(sextet);
      boolean isPresent = sextet.contains(5);
      System.out.println("5 is present: " + isPresent);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      list.add(3);
      list.add(4);
      list.add(5);
      list.add(6);
      Septet<Integer, Integer, Integer, Integer, Integer, Integer, String> septet 
         = sextet.add("Test");
      System.out.println(septet);
      Integer value = sextet.getValue0();
      System.out.println(value);
      Quintet<Integer, Integer, Integer, Integer,Integer> quintet 
         = sextet.removeFrom0();
      System.out.println(quintet);
      Sextet<Integer, Integer, Integer, Integer, Integer,Integer> sextet1 
         = Sextet.fromCollection(list);   
      System.out.println(sextet1);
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
[5, 6, 7, 8, 9, 10]
5 is present: true
[5, 6, 7, 8, 9, 10, Test]
5
[6, 7, 8, 9, 10]
[1, 2, 3, 4, 5, 6]

```