# Java 9 - 尝试资源改进

try-with-resources 语句是一个带有正式声明的一个或多个资源的 try 语句。这里的资源是一个对象，一旦不再需要就应该关闭。try-with-resources 语句确保每个资源在需求完成后关闭。任何实现 `java.lang.AutoCloseable` 或 `java.io.Closeable` 接口的对象都可以用作资源。

在 Java 9 之前，资源应在 try 之前或 try 语句内声明，如下所示的给定示例。在此示例中，我们将使用 `BufferedReader` 作为资源来读取字符串，然后关闭 `BufferedReader`。

## 测试器.java

[现场演示](http://tpcg.io/YTdfcl)

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.Reader;
import java.io.StringReader;

public class Tester {
   public static void main(String[] args) throws IOException {
      System.out.println(readData("test"));
   } 
   static String readData(String message) throws IOException {
      Reader inputString = new StringReader(message);
      BufferedReader br = new BufferedReader(inputString);
      try (BufferedReader br1 = br) {
         return br1.readLine();
      }
   }
}
```

### 输出

```
test
```

这里我们需要在 try 语句中声明一个资源 `br1`，然后使用它。在 Java 9 中，我们不再需要声明 `br1`，下面的程序将给出相同的结果。

## 测试器.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.Reader;
import java.io.StringReader;

public class Tester {
   public static void main(String[] args) throws IOException {
      System.out.println(readData("test"));
   } 
   static String readData(String message) throws IOException {
      Reader inputString = new StringReader(message);
      BufferedReader br = new BufferedReader(inputString);
      try (br) {
         return br.readLine();
      }
   }
}
```

### 输出

```
test
```