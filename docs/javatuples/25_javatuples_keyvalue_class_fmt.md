# JavaTuples - KeyValue 类

## 介绍

`org.javatuples.KeyValue`类表示一个元组，其中包含两个元素，位置 0 和 1 分别重命名为“key”和“value”。

## 类别声明

以下是`org.javatuples.KeyValue`类的声明-

```java
public final class KeyValue<A,B>
   extends Tuple
      implements IValue0<A>, IValue1<B>
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `KeyValue(A value0, B value1)` 这将创建一个键值元组。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `static <X> KeyValue<X,X> fromArray(X[] array)` 从数组创建元组。 |
| 2 | `static <X> KeyValue<X,X> fromCollection(Collection<X> collection)` 从集合创建元组。 |
| 3 | `static <X> KeyValue<X,X> fromIterable(Iterable<X> iterable)` 从可迭代创建元组。 |
| 4 | `static <X> KeyValue<X,X> fromIterable(Iterable<X> iterable, int index)` 从指定索引开始，从可迭代创建元组。 |
| 5 | `A getKey()` 归还钥匙。 |
| 6 | `int getSize()` 返回元组的大小。 |
| 7 | `A getValue()` 返回元组的值。 |
| 8 | `<X> KeyValue<X,B> setKey(X key)` 设置标签并返回元组。 |
| 9 | `<X> KeyValue<A,Y> setValue(Y value)` 设置值并返回元组。 |
| 10 | `static <A,B> KeyValue<A,B> with(A value0, B value1)` 使用给定值创建元组。 |

## 方法继承

该类继承了以下类的方法 -
*   `org.javatuples.Tuple`
*   `Object`

## 例子

让我们看看`KeyValue`类的实际应用。在这里我们将看到如何使用各种方法。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的`java`类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import java.util.ArrayList;
import java.util.List;
import org.javatuples.KeyValue;
public class TupleTester {
   public static void main(String args[]){
      KeyValue<Integer, Integer> keyValue = KeyValue.with(5,6);
      System.out.println(keyValue);
      List<Integer> list = new ArrayList<>();
      list.add(1);
      list.add(2);
      Integer key = KeyValue.getKey();
      System.out.println(key);
      Integer value = KeyValue.getValue();
      System.out.println(value);
      KeyValue<Integer, Integer> keyValue1 = KeyValue.fromCollection(list);   
      System.out.println(keyValue1);
   }
}
```

**验证结果**

使用`javac`编译器编译类，如下所示 -

```shell
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行`TupleTester`查看结果 -

```shell
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

## 输出

验证输出

```
[5, 6]
[1, 2]
```