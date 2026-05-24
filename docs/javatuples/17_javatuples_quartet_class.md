# JavaTuples - 四重奏类

* * *

## 介绍

org.javatuples.Quartet类表示具有四个元素**的**Tuple。

## 类别声明

**以下是org.javatuples.Quartet**类的声明-

```
public final class Quartet<A, B, C, D>
   extends Tuple
      implements IValue0<A>, IValue1<B>, IValue2<C>, IValue3<D>

```

## 类构造函数

| 先生。 | 构造函数及描述 |
| 1 | **四重奏(A值0、B值1、C值2、D值3)**这将创建一个四方元组。 |

## 类方法

类似地，setAt1() 到 setAt3() 设置索引 1 处的值，依此类推。

| 先生。 | 方法及说明 |
| 1 | **五重奏加法（单元元组）**此方法返回一个五元组。类似地，还可以使用其他添加元组的方法，例如 add(Pair tuple) 返回 Sextet，而 upto add(Sextet tuple) 返回 Decade 元组。 |
| 2 | **五重奏相加(X0值)**此方法向元组添加一个值并返回一个五元组。类似地，还可以使用其他方法来添加值，例如 add(X0 value0, X1 value1) 返回 Sextet 等等，直到 add() 具有六个参数。 |
| 3 | **五重奏 addAt0(单位值)**此方法在索引 0 处添加一个 Unit 元组并返回一个 Quintet 元组。类似地，可以使用其他添加元组的方法，例如 addAt0(Pair value) 返回 Sextet 等等，直到 addAt0(Sextet)。其他类似的方法有 addAt1(Unit value)，它在索引 0 处添加一个单位，并且具有类似的方法直至 addAt2(Sextet)。 |
| 4 | **五重奏addAt0(X0值)**此方法在索引 0 处添加一个值并返回一个五元组。类似地，还可以使用其他方法来添加值，例如 addAt0(X0 value0, X1 value1) 返回 Sextet 等等，直到带有六个参数的 addAt0()。其他类似的方法有 addAt1(X0 value)，它在索引 0 处添加一个值，并且具有与具有六个参数的 addAt2() 类似的方法。 |
| 5 | **static <X> 四重奏 <X,X,X,X> fromArray(X[] array)**从数组创建元组。 |
| 6 | **static <X> Quartet<X,X,X,X> fromCollection(Collection<X> 集合)**从集合创建元组。 |
| 7 | **static <X> Quartet<X,X,X,X> fromIterable(Iterable<X> iterable)**从可迭代创建元组。 |
| 8 | **static <X> Quartet<X,X,X,X> fromIterable(Iterable<X> iterable, int index)**从指定索引开始，从可迭代创建元组。 |
| 9 | **int getSize()**返回元组的大小。 |
| 10 | **一个 getValue0()**返回索引 0 处元组的值。同样，getValue1() 到 getValue3() 返回索引 1 处的值，依此类推。 |
| 11 | **三元组<B,C,D> removeFrom0()**删除索引 0 处元组的值后返回元组。类似地，removeFrom1() 到removeFrom3() 在删除索引1 处元组的值后返回元组，依此类推。 |
| 12 | **<X> 四重奏<X,B,C,D> setAt0(X 值)**将元组的值设置为索引 0。 |
| 13 | **静态 <A> 四重奏 <A,B,C,D> with(A value0, B value1, C value2, D value3)**使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法 -

*   org.javatuples.Tuple

*   目的

## 例子

让我们看看四重奏班的实际行动。在这里我们将看到如何使用各种方法。

**在C:\>JavaTuples**中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Quartet;
import org.javatuples.Quintet;
import org.javatuples.Triplet;

public class TupleTester {
   public static void main(String args[]){
      Quartet<Integer, Integer, Integer, Integer> quartet = Quartet.with(
         5, 6, 7,8
      );
      System.out.println(quartet);
      boolean isPresent = quartet.contains(5);
      System.out.println("5 is present: " + isPresent);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      list.add(3);
      list.add(4);
      Quintet<Integer, Integer, Integer, Integer, String> quintet = quartet.add("Test");
      System.out.println(quintet);
      Integer value = quartet.getValue0();
      System.out.println(value);
      Triplet<Integer, Integer, Integer> triplet = quartet.removeFrom0();
      System.out.println(triplet);
      Quartet<Integer, Integer, Integer, Integer> quartet1 = Quartet.fromCollection(list);   
      System.out.println(quartet1);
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
[5, 6, 7, 8]
5 is present: true
[5, 6, 7, 8, Test]
5
[6, 7, 8]
[1, 2, 3, 4]

```