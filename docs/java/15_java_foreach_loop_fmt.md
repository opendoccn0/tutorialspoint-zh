# Java - 对于每个循环

`foreach循环`是一种特殊的重复控制结构，它允许您高效地编写需要执行特定次数的循环。

即使您不知道某个任务要重复多少次，`foreach循环`也很有用。

## 句法

以下是增强 `for` 循环的语法：

```
for(declaration : expression) {
   // Statements
}
```

- `声明` - 新声明的块变量的类型与您正在访问的数组元素兼容。该变量将在 `for` 块中可用，并且其值将与当前数组元素相同。
- `表达式` - 其计算结果为您需要循环遍历的数组。该表达式可以是数组变量或返回数组的方法调用。

## 实施例1

在此示例中，我们展示了如何使用 `foreach` 循环来打印整数列表的内容。在这里，我们创建一个整数列表，并为其初始化一些值。然后使用 `foreach` 循环打印每个数字。

```java
import java.util.Arrays;
import java.util.List;

public class Test {

   public static void main(String args[]) {
      List<Integer> numbers = Arrays.asList(10, 20, 30, 40, 50);

      for(Integer x : numbers ) {
         System.out.print( x );
         System.out.print(",");
      }
   }
}
```

### 输出

```
10, 20, 30, 40, 50,
```

## 实施例2

在此示例中，我们展示了如何使用 `foreach` 循环来打印字符串列表的内容。在这里，我们创建一个字符串数组作为名称，并为其初始化一些值。然后使用 `foreach` 循环打印每个名称。

```java
import java.util.Arrays;
import java.util.List;

public class Test {

   public static void main(String args[]) {
      List<String> names = Arrays.asList("James", "Larry", "Tom", "Lacy");

      for( String name : names ) {
         System.out.print( name );
         System.out.print(",");
      }
   }
}
```

### 输出

```
James, Larry, Tom, Lacy,
```

## 实施例3

在此示例中，我们展示了如何使用 `foreach` 循环来打印 `Student` 对象数组的内容。在这里，我们创建了一个 `Student` 数组作为 `Student` 对象，并为其初始化了一些值。然后使用 `foreach` 循环打印每个名称。

```java
public class Test {

   public static void main(String args[]) {
      Student[] students = { new Student(1, "Julie"), new Student(3, "Adam"), new Student(2, "Robert") };

      for( Student student : students ) {
         System.out.print( student );
         System.out.print(",");
      }
   }
}
class Student {
   int rollNo;
   String name;

   Student(int rollNo, String name){
      this.rollNo = rollNo;
      this.name = name;
   }

   @Override
   public String toString() {
      return "[ " + this.rollNo + ", " + this.name + " ]";
   }
}
```

### 输出

```
[ 1, Julie ],[ 3, Adam ],[ 2, Robert ],
```