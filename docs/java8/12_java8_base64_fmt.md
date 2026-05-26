# Java 8 - Base64

在 Java 8 中，Base64 终于得到了应有的回报。Java 8 现在具有用于 Base64 编码的内置编码器和解码器。在Java 8中，我们可以使用三种类型的Base64编码。

*   **简单**- 输出映射到 A-Za-z0-9+/ 中的一组字符。编码器不会在输出中添加任何换行，解码器会拒绝除 A-Za-z0-9+/ 之外的任何字符。
*   **URL** - 输出映射到 A-Za-z0-9+_ 中的字符集。输出是 URL 和文件名安全的。
*   **MIME** - 输出映射为 MIME 友好格式。输出以每行不超过 76 个字符的形式表示，并使用回车符 '\r' 后跟换行符 '\n' 作为行分隔符。编码输出末尾不存在行分隔符。

## 嵌套类

| 先生。 | 嵌套类和描述 |
| :--- | :--- |
| 1 | 静态类 `Base64.Decoder` 此类实现一个解码器，用于使用 RFC 4648 和 RFC 2045 中指定的 Base64 编码方案解码字节数据。 |
| 2 | 静态类 `Base64.Encoder` 此类实现了一个编码器，用于使用 RFC 4648 和 RFC 2045 中指定的 Base64 编码方案对字节数据进行编码。 |

## 方法

| 先生。 | 方法名称和描述 |
| :--- | :--- |
| 1 | 静态 `Base64.Decoder getDecoder()` 返回使用 Basic 类型 base64 编码方案进行解码的 `Base64.Decoder`。 |
| 2 | 静态 `Base64.Encoder getEncoder()` 返回使用 Basic 类型 base64 编码方案进行编码的 `Base64.Encoder`。 |
| 3 | 静态 `Base64.Decoder getMimeDecoder()` 返回使用 MIME 类型 base64 解码方案进行解码的 `Base64.Decoder`。 |
| 4 | 静态 `Base64.Encoder getMimeEncoder()` 返回使用 MIME 类型 base64 编码方案进行编码的 `Base64.Encoder`。 |
| 5 | 静态 `Base64.Encoder getMimeEncoder(int lineLength, byte[] lineSeparator)` 返回一个 `Base64.Encoder`，它使用具有指定行长度和行分隔符的 MIME 类型 base64 编码方案进行编码。 |
| 6 | 静态 `Base64.Decoder getUrlDecoder()` 返回一个 `Base64.Decoder`，它使用 URL 和 Filename 安全类型 base64 编码方案进行解码。 |
| 7 | 静态 `Base64.Encoder getUrlEncoder()` 返回使用 URL 和文件名安全类型 base64 编码方案进行编码的 `Base64.Encoder`。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.lang.Object`

## Base64 示例

使用您选择的任何编辑器（例如 C:/> JAVA）创建以下 Java 程序。

### Java8Tester.java

[现场演示](http://tpcg.io/KVabSJ)

```java
import java.util.Base64;
import java.util.UUID;
import java.io.UnsupportedEncodingException;

public class HelloWorld {

   public static void main(String args[]) {

      try {

         // Encode using basic encoder
         String base64encodedString = Base64.getEncoder().encodeToString(
            "TutorialsPoint?java8".getBytes("utf-8"));
         System.out.println("Base64 Encoded String (Basic) :" + base64encodedString);

         // Decode
         byte[] base64decodedBytes = Base64.getDecoder().decode(base64encodedString);

         System.out.println("Original String: " + new String(base64decodedBytes, "utf-8"));
         base64encodedString = Base64.getUrlEncoder().encodeToString(
            "TutorialsPoint?java8".getBytes("utf-8"));
         System.out.println("Base64 Encoded String (URL) :" + base64encodedString);

         StringBuilder stringBuilder = new StringBuilder();

         for (int i = 0; i < 10; ++i) {
            stringBuilder.append(UUID.randomUUID().toString());
         }

         byte[] mimeBytes = stringBuilder.toString().getBytes("utf-8");
         String mimeEncodedString = Base64.getMimeEncoder().encodeToString(mimeBytes);
         System.out.println("Base64 Encoded String (MIME) :" + mimeEncodedString);

      } catch(UnsupportedEncodingException e) {
         System.out.println("Error :" + e.getMessage());
      }
   }
}
```

### 验证结果

使用`javac`编译器编译该类，如下所示 -

```
C:\JAVA>javac Java8Tester.java
```

现在运行 `Java8Tester`，如下所示 -

```
C:\JAVA>java Java8Tester
```

它应该产生以下输出 -

```
Base64 Encoded String (Basic) :VHV0b3JpYWxzUG9pbnQ_amF2YTg=
Original String: TutorialsPoint?java8
Base64 Encoded String (URL) :VHV0b3JpYWxzUG9pbnQ_amF2YTg=
Base64 Encoded String (MIME) :YmU3NWY2ODktNGM5YS00ODlmLWI2MTUtZTVkOTk2YzQ1Njk1Y2EwZTg2OTEtMmRiZC00YTQ1LWJl
NTctMTI1MWUwMTk0ZWQyNDE0NDAwYjgtYTYxOS00NDY5LTllYTctNjc1YzE3YWJhZTk1MTQ2MDQz
NDItOTAyOC00ZWI0LThlOTYtZWU5YzcwNWQyYzVhMTQxMWRjYTMtY2MwNi00MzU0LTg0MTgtNGQ1
MDkwYjdiMzg2ZTY0OWU5MmUtZmNkYS00YWEwLTg0MjQtYThiOTQxNDQ2YzhhNTVhYWExZjItNjU2
Mi00YmM4LTk2ZGYtMDE4YmY5ZDZhMjkwMzM3MWUzNDMtMmQ3MS00MDczLWI0Y2UtMTQxODE0MGU5
YjdmYTVlODUxYzItN2NmOS00N2UyLWIyODQtMThlMWVkYTY4M2Q1YjE3YTMyYmItZjllMS00MTFk
LWJiM2UtM2JhYzUxYzI5OWI4
```