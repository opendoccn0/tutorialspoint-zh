# Apache Commons IO - IO案例

IO 大小写敏感的枚举。不同的操作系统对于文件名区分大小写有不同的规则。例如，Windows 的文件命名不区分大小写，而 Unix 区分大小写。`IOCase` 捕获了该差异，提供了一个枚举来控制如何执行文件名比较。它还提供了使用枚举来执行比较的方法。

## 枚举声明

以下是 `org.apache.commons.io.IOCase` 枚举的声明：

```java
public enum IOCase
   extends Enum<IOCase> implements Serializable
```

## IOCase 枚举示例

下面给出了 `IOCase` 枚举的示例：

### IOTester.java

```java
import java.io.IOException;
import org.apache.commons.io.IOCase;
public class IOTester {
   public static void main(String[] args) {
      try {
         usingIOCase();
      } catch(IOException e) {
         System.out.println(e.getMessage());
      }
   }
   public static void usingIOCase() throws IOException {
      String text = "Welcome to TutorialsPoint. Simply Easy Learning.";
      String text1 = "WELCOME TO TUTORIALSPOINT. SIMPLY EASY LEARNING.";
      System.out.println("Ends with Learning (case sensitive): " + IOCase.SENSITIVE.checkEndsWith(text1, "Learning."));
      System.out.println("Ends with Learning (case insensitive): " + IOCase.INSENSITIVE.checkEndsWith(text1, "Learning."));
      System.out.println("Equality Check (case sensitive): " + IOCase.SENSITIVE.checkEquals(text, text1));
      System.out.println("Equality Check (case insensitive): " + IOCase.INSENSITIVE.checkEquals(text, text1));
   }
}
```

### 输出

它将打印以下结果：

```
Ends with Learning (case sensitive): false
Ends with Learning (case insensitive): true
Equality Check (case sensitive): false
Equality Check (case insensitive): true
```