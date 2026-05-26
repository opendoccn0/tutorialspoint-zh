# Java - Set接口

Set 是不能包含重复元素的集合。它对数学集合抽象进行建模。

`Set`接口仅包含从`Collection`继承的方法，并添加了禁止重复元素的限制。

`Set`还对`equals`和`hashCode`操作的契约添加了更强大的约束，允许`Set`实例进行有意义的比较，即使它们的实现类型不同。

下表总结了`Set`声明的方法：

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `add()` - 将一个对象添加到集合中。 |
| 2 | `clear()` - 从集合中删除所有对象。 |
| 3 | `contains()` - 如果指定对象是集合中的元素，则返回`true`。 |
| 4 | `isEmpty()` - 如果集合没有元素，则返回`true`。 |
| 5 | `iterator()` - 返回集合的`Iterator`对象，该对象可用于检索对象。 |
| 6 | `remove()` - 从集合中删除指定的对象。 |
| 7 | `size()` - 返回集合中元素的数量。 |

## 示例1

`Set`在`HashSet`、`TreeSet`、`LinkedHashSet`等各种类中都有其实现。以下是使用`HashSet`解释`Set`功能的示例：

```java
import java.util.HashSet;
import java.util.Set;

public class SetDemo {

  public static void main(String args[]) { 
      int count[] = {34, 22,10,60,30,22};
      Set<Integer> set = new HashSet<>();
      try {
         for(int i = 0; i < 5; i++) {
            set.add(count[i]);
         }
         System.out.println(set);
      }
      catch(Exception e) {}
   }
}
```

## 输出

```
[34, 22, 10, 60, 30]
The sorted list is:
[10, 22, 30, 34, 60]
The First element of the set is: 10
The last element of the set is: 60
```

## 示例2

`Set`在`HashSet`、`TreeSet`、`LinkedHashSet`等各种类中都有其实现。以下是使用`TreeSet`解释`Set`功能的示例：

```java
import java.util.HashSet;
import java.util.Set;
import java.util.TreeSet;

public class SetDemo {

  public static void main(String args[]) { 
      int count[] = {34, 22,10,60,30,22};
      Set<Integer> set = new HashSet<>();
      try {
         for(int i = 0; i < 5; i++) {
            set.add(count[i]);
         }
         System.out.println(set);

         TreeSet<Integer> sortedSet = new TreeSet<>(set);
         System.out.println("The sorted list is:");
         System.out.println(sortedSet);

         System.out.println("The First element of the set is: "+ (Integer)sortedSet.first());
         System.out.println("The last element of the set is: "+ (Integer)sortedSet.last());
      }
      catch(Exception e) {}
   }
}
```

## 输出

```
[34, 22, 10, 60, 30]
The sorted list is:
[10, 22, 30, 34, 60]
The First element of the set is: 10
The last element of the set is: 60
```

## 示例3

`Set`在`HashSet`、`TreeSet`、`LinkedHashSet`等各种类中都有其实现。以下是使用`TreeSet`操作解释`Set`功能的示例：

```java
import java.util.HashSet;
import java.util.Set;
import java.util.TreeSet;

public class SetDemo {

  public static void main(String args[]) { 
      int count[] = {34, 22,10,60,30,22};
      Set<Integer> set = new HashSet<>();
      try {
         for(int i = 0; i < 5; i++) {
            set.add(count[i]);
         }
         System.out.println(set);

         TreeSet<Integer> sortedSet = new TreeSet<>(set);
         System.out.println("The sorted list is:");
         System.out.println(sortedSet);

         sortedSet.clear();
         System.out.println("The sorted list is:");
         System.out.println(sortedSet);
      }
      catch(Exception e) {}
   }
}
```

## 输出

```
[34, 22, 10, 60, 30]
The sorted list is:
[10, 22, 30, 34, 60]
The sorted list is:
[]
```

`java_collections.htm`