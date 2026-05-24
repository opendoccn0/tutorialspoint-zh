# JavaTuples - 十年课程

* * *

## 介绍

org.javatuples.Decade类表示具有十个元素**的**元组。

## 类别声明

**以下是org.javatuples.Decade**类的声明-

```
public final class Decade<A, B, C, D, E, F, G, H, I, J>
   extends Tuple
      implements IValue0<A>, IValue1<B>, 
         IValue2<C>, IValue3<D>, IValue4<E>,
            IValue5<F>, IValue6<G>, IValue7<H>,
               IValue8<I>, IValue9<J>

```

## 类构造函数

| 先生。 | 构造函数及描述 |
| 1 | **十进制(A值0、B值1、C值2、D值3、E值4、F值5、G值6、H值7、I值8、I值9)**这将创建一个十年元组。 |

## 类方法

类似地，setAt1() 到 setAt9() 设置索引 1 处的值，依此类推。

| 先生。 | 方法及说明 |
| 1 | **static <X> Decade<X,X,X,X,X,X,X,X,X,X > fromArray(X[] 数组)**从数组创建元组。 |
| 2 | **static <X> Decade<X,X,X,X,X,X,X,X,X,X> fromCollection(Collection<X> 集合)**从集合创建元组。 |
| 3 | **static <X> Decade<X,X,X,X,X,X,X,X,X,X> fromIterable(Iterable<X> 可迭代)**从可迭代创建元组。 |
| 4 | **static <X> Decade<X,X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable, int index)**从指定索引开始，从可迭代创建元组。 |
| 5 | **int getSize()**返回元组的大小。 |
| 6 | **一个 getValue0()**返回索引 0 处元组的值。同样，getValue1() 到 getValue9() 返回索引 1 处的值，依此类推。 |
| 7 | **Ennead<B,C,D,E,F,G,H,I,J> removeFrom0()**删除索引 0 处元组的值后返回元组。类似地，removeFrom1() 到removeFrom9() 在删除索引1 处元组的值后返回元组，依此类推。 |
| 8 | **<X> 十进制<X,B,C,D,E,F,G,H,I,J> setAt0(X 值)**将元组的值设置为索引 0。 |
| 9 | **静态 <A> 十进制 <A,B,C,D,E,F,G,H,I,J> with(A 值 0, B 值 1, C 值 2, D 值 3, E 值 4, F 值 5, G 值 6, H价值7，我价值8，我价值9）**使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法 -

*   org.javatuples.Tuple

*   目的

## 例子

让我们看看 Ennead 类的实际应用。在这里我们将看到如何使用各种方法。

**在C:\>JavaTuples**中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.Decade;
import org.javatuples.Ennead;
public class TupleTester {
   public static void main(String args[]){
      Decade<Integer, Integer, Integer, Integer, 
         Integer,Integer,Integer,Integer, Integer, Integer> 
      decade = Decade.with(5, 6, 7,8,9,10,11,12,13,14);
      System.out.println(decade);
      boolean isPresent = decade.contains(5);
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
      list.add(10);
      Integer value = decade.getValue0();
      System.out.println(value);
      Ennead<Integer, Integer, Integer, Integer,Integer, 
         Integer,Integer, Integer, Integer> ennead = decade.removeFrom0();
      System.out.println(ennead);
      Decade<Integer, Integer, Integer, Integer, Integer,
         Integer, Integer, Integer,Integer, Integer> 
         decade1 = Decade.fromCollection(list);   
      System.out.println(decade1);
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
[5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
5 is present: true
5
[6, 7, 8, 9, 10, 11, 12, 13, 14]
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

```