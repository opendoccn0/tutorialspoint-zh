# Apache Commons Collections - 包含

Apache Commons Collections 库的 `CollectionUtils` 类为涵盖广泛用例的常见操作提供了各种实用方法。它有助于避免编写样板代码。该库在 jdk 8 之前非常有用，因为 Java 8 的 Stream API 现在提供了类似的功能。

## 检查子列表

`CollectionUtils` 的 `isSubCollection()` 方法可用于检查集合是否包含给定集合。

### 宣言

以下是声明

`org.apache.commons.collections4.CollectionUtils.isSubCollection()` 方法 -

```java
public static boolean isSubCollection(Collection<?> a, Collection<?> b)
```

### 参数

*   `a` - 第一个（子）集合不能为空。
*   `b` - 第二个（超级）集合不能为空。

### 返回值

当且仅当 `a` 是 `b` 的子集合时才为真。

### 例子

以下示例显示了 `org.apache.commons.collections4.CollectionUtils.isSubCollection()` 方法的用法。我们将检查一个列表是否是另一个列表的一部分。

```java
import java.util.Arrays;
import java.util.List;
import org.apache.commons.collections4.CollectionUtils;

public class CollectionUtilsTester {
   public static void main(String[] args) {
      //checking inclusion
      List<String> list1 = Arrays.asList("A","A","A","C","B","B");
      List<String> list2 = Arrays.asList("A","A","B","B");
      System.out.println("List 1: " + list1);
      System.out.println("List 2: " + list2);
      System.out.println("Is List 2 contained in List 1: " + CollectionUtils.isSubCollection(list2, list1));
   }
}
```

### 输出

您将收到以下输出 -

```
List 1: [A, A, A, C, B, B]
List 2: [A, A, B, B]
Is List 2 contained in List 1: true
```