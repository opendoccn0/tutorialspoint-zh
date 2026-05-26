# Java - 集合算法

集合框架定义了几种可应用于集合和映射的算法。

这些算法在 `Collections` 类中定义为静态方法。其中一些方法可能会抛出 `ClassCastException`（在尝试比较不兼容类型时发生）或 `UnsupportedOperationException`（在尝试修改不可修改的集合时发生）。

下表总结了集合框架算法中定义的方法：

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `static int binarySearch(List list, Object value, Comparator c)` 在根据 `c` 排序的列表中搜索值。返回值在列表中的位置，如果未找到值则返回 -1。 |
| 2 | `static int binarySearch(List list, Object value)` 在列表中搜索值。该列表必须排序。返回值在列表中的位置，如果未找到值则返回 -1。 |
| 3 | `static void copy(List list1, List list2)` 将 `list2` 的元素复制到 `list1`。 |
| 4 | `static Enumeration enumeration(Collection c)` 返回 `c` 的枚举。 |
| 5 | `static void fill(List list, Object obj)` 将 `obj` 分配给列表的每个元素。 |
| 6 | `static int indexOfSubList(List list, List sublist)` 在列表中搜索第一次出现的 `sublist`。返回第一个匹配项的索引，如果未找到匹配项，则返回 -1。 |
| 7 | `static int lastIndexOfSubList(List list, List sublist)` 在列表中搜索最后一次出现的 `sublist`。返回最后一个匹配项的索引，如果未找到匹配项，则返回 -1。 |
| 8 | `static ArrayList list(Enumeration enum)` 返回包含 `enum` 元素的 `ArrayList`。 |
| 9 | `static Object max(Collection c, Comparator comp)` 返回由 `comp` 确定的 `c` 中的最大元素。 |
| 10 | `static Object max(Collection c)` 返回 `c` 中由自然排序确定的最大元素。集合不需要排序。 |
| 11 | `static Object min(Collection c, Comparator comp)` 返回由 `comp` 确定的 `c` 中的最小元素。集合不需要排序。 |
| 12 | `static Object min(Collection c)` 返回 `c` 中由自然排序确定的最小元素。 |
| 13 | `static List nCopies(int num, Object obj)` 返回不可变列表中包含的 `obj` 的 `num` 个副本。`num` 必须大于或等于零。 |
| 14 | `static boolean replaceAll(List list, Object old, Object new)` 将列表中所有出现的旧项替换为新项。如果至少发生了一次替换，则返回 `true`。返回 `false`，否则。 |
| 15 | `static void reverse(List list)` 反转列表中的顺序。 |
| 16 | `static Comparator reverseOrder()` 返回一个反向比较器。 |
| 17 | `static void rotate(List list, int n)` 将列表向右旋转 `n` 位。要向左旋转，请对 `n` 使用负值。 |
| 18 | `static void shuffle(List list, Random r)` 使用 `r` 作为随机数源来对列表中的元素进行洗牌（即随机化）。 |
| 19 | `static void shuffle(List list)` 随机排列（即随机化）列表中的元素。 |
| 20 | `static Set singleton(Object obj)` 将 `obj` 作为不可变集返回。这是将单个对象转换为集合的简单方法。 |
| 21 | `static List singletonList(Object obj)` 将 `obj` 作为不可变列表返回。这是将单个对象转换为列表的简单方法。 |
| 22 | `static Map singletonMap(Object k, Object v)` 返回键/值对 `k/v` 作为不可变映射。这是将单个键/值对转换为映射的简单方法。 |
| 23 | `static void sort(List list, Comparator comp)` 根据 `comp` 确定对列表元素进行排序。 |
| 24 | `static void sort(List list)` 根据列表元素的自然顺序对列表元素进行排序。 |
| 25 | `static void swap(List list, int idx1, int idx2)` 交换列表中由 `idx1` 和 `idx2` 指定的索引处的元素。 |
| 26 | `static Collection synchronizedCollection(Collection c)` 返回由 `c` 支持的线程安全集合。 |
| 27 | `static List synchronizedList(List list)` 返回由 `list` 支持的线程安全列表。 |
| 28 | `static Map synchronizedMap(Map m)` 返回 `m` 支持的线程安全映射。 |
| 29 | `static Set synchronizedSet(Set s)` 返回由 `s` 支持的线程安全集。 |
| 30 | `static SortedMap synchronizedSortedMap(SortedMap sm)` 返回由 `sm` 支持的线程安全排序映射。 |
| 31 | `static SortedSet synchronizedSortedSet(SortedSet ss)` 返回由 `ss` 支持的线程安全排序集。 |
| 32 | `static Collection unmodifiableCollection(Collection c)` 返回由 `c` 支持的不可修改的集合。 |
| 33 | `static List unmodifiableList(List list)` 返回由 `list` 支持的不可修改列表。 |
| 34 | `static Map unmodifiableMap(Map m)` 返回由 `m` 支持的不可修改的映射。 |
| 35 | `static Set unmodifiableSet(Set s)` 返回由 `s` 支持的不可修改的集合。 |
| 36 | `static SortedMap unmodifiableSortedMap(SortedMap sm)` 返回由 `sm` 支持的不可修改的排序映射。 |
| 37 | `static SortedSet unmodifiableSortedSet(SortedSet ss)` 返回由 `ss` 支持的不可修改的排序集。 |

## 实施例1

下面是一个示例，演示了使用 `LinkedList` 添加元素并按相反顺序对其元素进行排序的各种算法。使用迭代器，迭代列表，然后打乱列表，最后检索并打印最小值和最大值。

```java
import java.util.Collections;
import java.util.Comparator;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.List;
public class AlgorithmsDemo {

   public static void main(String args[]) {

      // Create and initialize linked list
      List<Integer> ll = new LinkedList<>();
      ll.add(Integer.valueOf(-8));
      ll.add(Integer.valueOf(20));
      ll.add(Integer.valueOf(-20));
      ll.add(Integer.valueOf(8));

      // Create a reverse order comparator
      Comparator<Integer> r = Collections.reverseOrder();

      // Sort list by using the comparator
      Collections.sort(ll, r);

      // Get iterator
      Iterator<Integer> li = ll.iterator();
      System.out.print("List sorted in reverse: ");

      while(li.hasNext()) {
         System.out.print(li.next() + " ");
      }
      System.out.println();
   }
}
```

### 输出

```
List sorted in reverse: 20 8 -8 -20
```

## 实施例2

下面是一个示例，演示了使用 `LinkedList` 添加元素并按自然顺序对其元素进行排序的各种算法。使用迭代器，迭代列表，然后打乱列表，最后检索并打印最小值和最大值。

```java
import java.util.Collections;
import java.util.Comparator;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.List;
public class AlgorithmsDemo {

   public static void main(String args[]) {

      // Create and initialize linked list
      List<Integer> ll = new LinkedList<>();
      ll.add(Integer.valueOf(-8));
      ll.add(Integer.valueOf(20));
      ll.add(Integer.valueOf(-20));
      ll.add(Integer.valueOf(8));

      // Sort list by using the default comparator
      Collections.sort(ll);

      // Get iterator
      Iterator<Integer> li = ll.iterator();
      System.out.print("List sorted: ");

      while(li.hasNext()) {
         System.out.print(li.next() + " ");
      }
      System.out.println();
      Collections.shuffle(ll);

      // display randomized list
      li = ll.iterator();
      System.out.print("List shuffled: ");

      while(li.hasNext()) {
         System.out.print(li.next() + " ");
      }

      System.out.println();
      System.out.println("Minimum: " + Collections.min(ll));
      System.out.println("Maximum: " + Collections.max(ll));
   }
}
```

### 输出

```
List sorted: -20 -8 8 20 
List shuffled: -20 -8 20 8 
Minimum: -20
Maximum: 20
```

## 实施例3

下面是一个示例，演示了使用 `LinkedList` 添加 `String` 元素并按自然顺序对其元素进行排序的各种算法。打印列表，然后打乱列表，最后检索并打印最小值和最大值。

```java
import java.util.Collections;
import java.util.Comparator;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.List;

public class AlgorithmsDemo {

   public static void main(String args[]) {

      // Create and initialize linked list
      List<String> list = new LinkedList<>();
      list.add("Ram");
      list.add("Mohan");
      list.add("Julie");
      list.add("Raheem");

      // Sort list by using the default comparator
      Collections.sort(list);

      // print the sorted list
      System.out.println("Sorted List: " + list);

      // shuffle the list
      Collections.shuffle(list);

      // print the shuffled list
      System.out.println("Shuffled List: " + list);

      System.out.println("Minimum: " + Collections.min(list));
      System.out.println("Maximum: " + Collections.max(list));
   }
}
```

### 输出

```
Sorted List: [Julie, Mohan, Raheem, Ram]
Shuffled List: [Mohan, Raheem, Julie, Ram]
Minimum: Julie
Maximum: Ram
```