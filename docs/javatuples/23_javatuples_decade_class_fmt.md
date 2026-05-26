# JavaTuples - 十年课程

## 介绍

`org.javatuples.Decade`类表示具有十个元素的元组。

## 类别声明

以下是`org.javatuples.Decade`类的声明：

```java
public final class Decade<A, B, C, D, E, F, G, H, I, J>
   extends Tuple
      implements IValue0<A>, IValue1<B>, 
         IValue2<C>, IValue3<D>, IValue4<E>,
            IValue5<F>, IValue6<G>, IValue7<H>,
               IValue8<I>, IValue9<J>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | **`Decade(A value0, B value1, C value2, D value3, E value4, F value5, G value6, H value7, I value8, J value9)`** 这将创建一个十年元组。 |

## 类方法

类似地，`setAt1()`到`setAt9()`设置索引1处的值，依此类推。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | **`static <X> Decade<X,X,X,X,X,X,X,X,X,X> fromArray(X[] array)`** 从数组创建元组。 |
| 2 | **`static <X> Decade<X,X,X,X,X,X,X,X,X,X> fromCollection(Collection<X> collection)`** 从集合创建元组。 |
| 3 | **`static <X> Decade<X,X,X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable)`** 从可迭代创建元组。 |
| 4 | **`static <X> Decade<X,X,X,X,X,X,X,X,X,X> fromIterable(Iterable<X> iterable, int index)`** 从指定索引开始，从可迭代创建元组。 |
| 5 | **`int getSize()`** 返回元组的大小。 |
| 6 | **`A getValue0()`** 返回索引0处元组的值。同样，`getValue1()`到`getValue9()`返回索引1处的值，依此类推。 |
| 7 | **`Ennead<B,C,D,E,F,G,H,I,J> removeFrom0()`** 删除索引0处元组的值后返回元组。类似地，`removeFrom1()`到`removeFrom9()`在删除索引1处元组的值后返回元组，依此类推。 |
| 8 | **`<X> Decade<X,B,C,D,E,F,G,H,I,J> setAt0(X value)`** 将元组的值设置为索引0。 |
| 9 | **`static <A> Decade<A,B,C,D,E,F,G,H,I,J> with(A value0, B value1, C value2, D value3, E value4, F value5, G value6, H value7, I value8, J value9)`** 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法：
* `org.javatuples.Tuple`
* `Object`

## 例子

让我们看看`Decade`类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的java类文件。

*文件：TupleTester.java*

```java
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
[5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
5 is present: true
[6, 7, 8, 9, 10, 11, 12, 13, 14]
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```