# JavaTuples - LabelValue 类

## 介绍

`org.javatuples.LabelValue`类表示一个元组，其中包含两个元素，位置 0 和 1 分别重命名为“label”和“value”。

## 类别声明

以下是`org.javatuples.LabelValue`类的声明：

```java
public final class LabelValue<A,B>
   extends Tuple
      implements IValue0<A>, IValue1<B>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `LabelValue(A值0,B值1)` 这将创建一个 LabelValue 元组。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `static <X> LabelValue<X,X> fromArray(X[] 数组)` 从数组创建元组。 |
| 2 | `static <X> LabelValue<X,X> fromCollection(Collection<X> 集合)` 从集合创建元组。 |
| 3 | `static <X> LabelValue<X,X> fromIterable(Iterable<X> 可迭代)` 从可迭代创建元组。 |
| 4 | `static <X> LabelValue<X,X> fromIterable(Iterable<X> 可迭代，int 索引)` 从指定索引开始，从可迭代创建元组。 |
| 5 | `A getLabel()` 返回标签。 |
| 6 | `int getSize()` 返回元组的大小。 |
| 7 | `A getValue()` 返回元组的值。 |
| 8 | `<X> LabelValue<X,B> setLabel(X 标签)` 设置标签并返回元组。 |
| 9 | `<X> LabelValue<A,Y> setValue(Y 值)` 设置值并返回元组。 |
| 10 | `static <A,B> LabelValue<A,B> with(A 值 0, B 值 1)` 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法：
* `org.javatuples.Tuple`
* `Object`

## 例子

让我们看看 LabelValue 类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.LabelValue;
public class TupleTester {
   public static void main(String args[]){
      LabelValue<Integer, Integer> labelValue = LabelValue.with(5,6);
      System.out.println(labelValue);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      Integer label = labelValue.getLabel();
      System.out.println(label);
      Integer value = labelValue.getValue();
      System.out.println(value);
      LabelValue<Integer, Integer> labelValue1 
         = LabelValue.fromCollection(list);   
      System.out.println(labelValue1);
   }
}
```

**验证结果**

使用`javac`编译器编译类，如下所示：

```shell
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行 TupleTester 查看结果：

```shell
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

## 输出

验证输出：

```
[5, 6]
[1, 2]
```