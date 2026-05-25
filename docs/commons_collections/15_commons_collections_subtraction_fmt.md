# Apache Commons Collections - 减法

Apache Commons Collections 库的 `CollectionUtils` 类为涵盖广泛用例的常见操作提供了各种实用方法。它有助于避免编写样板代码。该库在 jdk 8 之前非常有用，因为 Java 8 的 Stream API 现在提供了类似的功能。

## 检查减法

`CollectionUtils` 的 `subtract()` 方法可用于通过从一个集合中减去另一个集合的对象来获取新集合。

### 宣言

以下是 `org.apache.commons.collections4.CollectionUtils.subtract()` 方法的声明：

```java
public static <O> Collection<O> subtract(Iterable<? extends O> a, Iterable<? extends O> b)
```

### 参数

*   `a` - 要从中减去的集合，不能为空。
*   `b` - 要减去的集合，不能为空。

### 返回值

包含结果的新集合。

### 例子

以下示例显示了 `org.apache.commons.collections4.CollectionUtils.subtract()` 方法的用法。我们将得到两个列表的减法。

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
      System.out.println("List 1 - List 2: "+ CollectionUtils.subtract(list1, list2));
   }
}
```

### 输出

当您执行上述代码时，您应该看到以下输出：

```
List 1: [A, A, A, C, B, B]
List 2: [A, A, B, B]
List 1 - List 2: [A, C]
```