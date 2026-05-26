# Java - SortedMap 接口

SortedMap 接口扩展了 `Map`。它确保条目按升序键顺序维护。

当调用映射中没有项目时，有多个方法会抛出 `NoSuchElementException`。当对象与映射中的元素不兼容时，会引发 `ClassCastException`。如果在映射中不允许使用 null 时尝试使用 null 对象，则会引发 `NullPointerException`。

下表总结了 `SortedMap` 声明的方法 -

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `comparator()` 返回调用排序映射的比较器。如果调用映射使用自然排序，则返回 `null`。 |
| 2 | `firstKey()` 返回调用映射中的第一个键。 |
| 3 | `headMap(Object end)` 返回键小于 `end` 的映射条目的排序映射。 |
| 4 | `lastKey()` 返回调用映射中的最后一个键。 |
| 5 | `subMap(Object start, Object end)` 返回一个映射，其中包含键大于或等于 `start` 且小于 `end` 的条目。 |
| 6 | `tailMap(Object start)` 返回一个映射，其中包含键大于或等于 `start` 的条目。 |

## 实施例1

以下示例展示了如何使用 `TreeMap` 来获取 `SortedMap` 的值 -

```java
import java.util.Iterator;
import java.util.Map;
import java.util.Set;
import java.util.SortedMap;
import java.util.TreeMap;

public class MapDemo {

   public static void main(String args[]) {
      // Create a hash map
      SortedMap<String, Double> map = new TreeMap<>();

      // Put elements to the map
      map.put("Zara", Double.valueOf(3434.34));
      map.put("Mahnaz", Double.valueOf(123.22));
      map.put("Ayan", Double.valueOf(1378.00));
      map.put("Daisy", Double.valueOf(99.22));
      map.put("Qadir", Double.valueOf(-19.08));

      // Get a set of the entries
      Set<Map.Entry<String, Double>> set = map.entrySet();

      // Get an iterator
      Iterator<Map.Entry<String, Double>> i = set.iterator();

      // Display elements 
      while(i.hasNext()) {
         Map.Entry<String, Double> me = i.next();
         System.out.print(me.getKey() + ": ");
         System.out.println(me.getValue());
      }
   }
}
```

## 输出

```
Daisy: 99.22
Ayan: 1378.0
Zara: 3434.34
Qadir: -19.08
Mahnaz: 123.22
```

## 实施例2

以下示例展示了如何使用 `TreeMap` 设置 `SortedMap` 的值 -

```java
import java.util.Iterator;
import java.util.Map;
import java.util.Set;
import java.util.SortedMap;
import java.util.TreeMap;

public class MapDemo {

   public static void main(String args[]) {
      // Create a hash map
      SortedMap<String, Double> map = new TreeMap<>();

      // Put elements to the map
      map.put("Zara", Double.valueOf(3434.34));
      map.put("Mahnaz", Double.valueOf(123.22));
      map.put("Ayan", Double.valueOf(1378.00));
      map.put("Daisy", Double.valueOf(99.22));
      map.put("Qadir", Double.valueOf(-19.08));

      // Get a set of the entries
      Set<Map.Entry<String, Double>> set = map.entrySet();

      // Get an iterator
      Iterator<Map.Entry<String, Double>> i = set.iterator();

      // Display elements 
      while(i.hasNext()) {
         Map.Entry<String, Double> me = i.next();
         me.setValue(me.getValue() * 10);
         System.out.print(me.getKey() + ": ");
         System.out.println(me.getValue());
      }
   }
}
```

## 输出

```
Daisy: 992.2
Ayan: 13780.0
Zara: 34343.4
Qadir: -190.79999999999998
Mahnaz: 1232.2
```

## 实施例3

以下示例显示了如何使用 `TreeMap` 来获取排序映射条目的键 -

```java
import java.util.Iterator;
import java.util.Map;
import java.util.Set;
import java.util.SortedMap;
import java.util.TreeMap;

public class MapDemo {

   public static void main(String args[]) {
      // Create a hash map
      SortedMap<String, Double> map = new TreeMap<>();

      // Put elements to the map
      map.put("Zara", Double.valueOf(3434.34));
      map.put("Mahnaz", Double.valueOf(123.22));
      map.put("Ayan", Double.valueOf(1378.00));
      map.put("Daisy", Double.valueOf(99.22));
      map.put("Qadir", Double.valueOf(-19.08));

      // Get a set of the entries
      Set<Map.Entry<String, Double>> set = map.entrySet();

      // Get an iterator
      Iterator<Map.Entry<String, Double>> i = set.iterator();

      // Display elements 
      while(i.hasNext()) {
         Map.Entry<String, Double> me = i.next();
         System.out.println(me.getKey());
      }
   }
}
```

## 输出

```
Daisy
Ayan
Zara
Qadir
Mahnaz
```

`java_collections.htm`