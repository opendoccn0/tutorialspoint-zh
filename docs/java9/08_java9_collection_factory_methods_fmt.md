# Java 9 - 集合工厂方法

***

在 Java 9 中，`List`、`Set` 和 `Map` 接口中添加了新的工厂方法来创建不可变实例。这些工厂方法是方便的工厂方法，可以以不太冗长和简洁的方式创建集合。

## 创建集合的旧方法

[`现场演示`](http://tpcg.io/WNSvqD)

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

public class Tester {
   public static void main(String []args) {
      Set<String> set = new HashSet<>();
      set.add("A");
      set.add("B");
      set.add("C");
      set = Collections.unmodifiableSet(set);
      System.out.println(set);
      List<String> list = new ArrayList<>();

      list.add("A");
      list.add("B");
      list.add("C");
      list = Collections.unmodifiableList(list);
      System.out.println(list);
      Map<String, String> map = new HashMap<>();

      map.put("A","Apple");
      map.put("B","Boy");
      map.put("C","Cat");
      map = Collections.unmodifiableMap(map);
      System.out.println(map);
   }
}
```

## 输出

它将打印以下输出。

```
[A, B, C]
[A, B, C]
{A=Apple, B=Boy, C=Cat}
```

## 新方法

在 java 9 中，以下方法及其重载对应方法被添加到 `List`、`Set` 和 `Map` 接口中。

```java
static <E> List<E> of(E e1, E e2, E e3);
static <E> Set<E>  of(E e1, E e2, E e3);
static <K,V> Map<K,V> of(K k1, V v1, K k2, V v2, K k3, V v3);
static <K,V> Map<K,V> ofEntries(Map.Entry<? extends K,? extends V>... entries)
```

## 注意事项

*   对于 `List` 和 `Set` 接口，`of(...)` 方法被重载为具有 0 到 10 个参数，其中一个参数带有 `var args` 参数。
*   对于 `Map` 接口，`of(...)` 方法被重载为具有 0 到 10 个参数。
*   如果 `Map` 接口的参数超过 10 个，可以使用 `ofEntries(...)` 方法接受 `var args` 参数。

## 创建集合的新方法

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.AbstractMap;
import java.util.Map;
import java.util.Set;

public class Tester {

   public static void main(String []args) {
      Set<String> set = Set.of("A", "B", "C");      
      System.out.println(set);
      List<String> list = List.of("A", "B", "C");
      System.out.println(list);
      Map<String, String> map = Map.of("A","Apple","B","Boy","C","Cat");
      System.out.println(map);

      Map<String, String> map1 = Map.ofEntries (
         new AbstractMap.SimpleEntry<>("A","Apple"),
         new AbstractMap.SimpleEntry<>("B","Boy"),
         new AbstractMap.SimpleEntry<>("C","Cat"));
      System.out.println(map1);
   }
}
```

## 输出

它将打印以下输出。

```
[A, B, C]
[A, B, C]
{A=Apple, B=Boy, C=Cat}
{A=Apple, B=Boy, C=Cat}
```