# Servlet - 处理日期

---

使用 Servlet 最重要的优点之一是您可以使用核心 Java 中提供的大多数方法。本教程将带您了解Java提供的`Date`类，该类位于`java.util`包中，该类封装了当前日期和时间。

`Date`类支持两个构造函数。第一个构造函数使用当前日期和时间初始化对象。
```java
Date( )
```

以下构造函数接受一个参数，该参数等于自 1970 年 1 月 1 日午夜以来经过的毫秒数
```java
Date(long millisec)
```

一旦有了可用的`Date`对象，您就可以调用以下任何支持方法来处理日期 -

| 先生。 | 方法与说明 |
| --- | --- |
| 1 | **布尔值之后（日期日期）**如果调用的 Date 对象包含晚于 date 指定的日期，则返回 true，否则返回 false。 |
| 2 | **布尔值之前（日期日期）**如果调用的 Date 对象包含早于 date 指定的日期，则返回 true，否则返回 false。 |
| 3 | **对象克隆()**复制调用的 Date 对象。 |
| 4 | **int 比较（日期日期）**将调用对象的值与日期的值进行比较。如果值相等则返回 0。如果调用对象早于日期，则返回负值。如果调用对象晚于日期，则返回正值。 |
| 5 | **int compareTo(对象 obj)**如果 obj 属于 Date 类，则操作与 compareTo(Date) 相同。否则，它会抛出 ClassCastException。 |
| 6 | **布尔值等于（对象日期）**如果调用的 Date 对象包含与 date 指定的时间和日期相同的时间和日期，则返回 true，否则返回 false。 |
| 7 | **long getTime()**返回自 1970 年 1 月 1 日以来经过的毫秒数。 |
| 8 | **int 哈希码()**返回调用对象的哈希码。 |
| 9 | **void setTime(长时间)**设置由 time 指定的时间和日期，time 表示从 1970 年 1 月 1 日午夜开始经过的时间（以毫秒为单位）。 |
| 10 | **字符串转字符串()**将调用的 Date 对象转换为字符串并返回结果。 |

## 获取当前日期和时间
在 Java Servlet 中获取当前日期和时间非常容易。您可以使用带有 `toString()` 方法的简单 `Date` 对象来打印当前日期和时间，如下所示 -
```java
// Import required java libraries
import java.io.*;
import java.util.Date;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class CurrentDate extends HttpServlet {

   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Display Current Date & Time";
      Date date = new Date();
      String docType = "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
            "<head><title>" + title + "</title></head>\n" +
            "<body bgcolor = \"#f0f0f0\">\n" +
               "<h1 align = \"center\">" + title + "</h1>\n" +
               "<h2 align = \"center\">" + date.toString() + "</h2>\n" +
            "</body>
         </html>"
      );
   }
}
```

现在让我们编译上面的 servlet 并在 `web.xml` 中创建适当的条目，然后使用 URL `http://localhost:8080/CurrentDate` 调用此 servlet。这将产生以下结果 -
```
Display Current Date & Time
Mon Jun 21 21:46:49 GMT+04:00 2010
```

尝试刷新 URL `http://localhost:8080/CurrentDate`，每次刷新您都会发现秒数差异。

## 日期比较
正如我上面提到的，您可以在 Servlet 中使用所有可用的 Java 方法。如果您需要比较两个日期，请使用以下方法 -
*   您可以使用 `getTime()` 获取这两个对象自 1970 年 1 月 1 日午夜以来经过的毫秒数，然后比较这两个值。
*   您可以使用 `before()`、`after()` 和 `equals()` 方法。例如，由于该月的 12 号早于 18 号，因此 `new Date(99, 2, 12).before(new Date (99, 2, 18))` 返回 true。
*   您可以使用 `compareTo()` 方法，该方法由 `Comparable` 接口定义并由 `Date` 实现。

## 使用 SimpleDateFormat 格式化日期
`SimpleDateFormat` 是一个具体类，用于以区域设置敏感的方式格式化和解析日期。`SimpleDateFormat` 允许您首先选择任何用户定义的日期时间格式模式。

让我们将上面的示例修改如下 -
```java
// Import required java libraries
import java.io.*;
import java.text.*;
import java.util.Date;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class CurrentDate extends HttpServlet {

   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Display Current Date & Time";
      Date dNow = new Date( );
      SimpleDateFormat ft = new SimpleDateFormat ("E yyyy.MM.dd 'at' hh:mm:ss a zzz");
      String docType = "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
            "<head><title>" + title + "</title></head>\n" +
            "<body bgcolor = \"#f0f0f0\">\n" +
               "<h1 align = \"center\">" + title + "</h1>\n" +
               "<h2 align = \"center\">" + ft.format(dNow) + "</h2>\n" +
            "</body>
         </html>"
      );
   }
}
```

再次编译上面的 servlet，然后使用 URL `http://localhost:8080/CurrentDate` 调用该 servlet。这将产生以下结果 -
```
Display Current Date & Time
Mon 2010.06.21 at 10:06:44 PM GMT+04:00
```

## 简单的 DateFormat 格式代码
要指定时间格式，请使用时间模式字符串。在此模式中，所有 ASCII 字母都保留为模式字母，定义如下 -

| 特点 | 描述 | 例子 |
| --- | --- | --- |
| G | 时代代号 | 广告 |
| y | 四位数年份 | 2001年 |
| 中号 | 一年中的月份 | 七月或 07 |
| d | 一个月中的某一天 | 10 |
| H | AM/PM 时间 (1~12) | 12 |
| H | 一天中的小时（0~23） | 22 |
| 米 | 小时中的分钟 | 30 |
| s | 分钟内的秒数 | 55 |
| S | 毫秒 | 234 |
| 乙 | 一周中的某一天 | 周二 |
| D | 一年中的某一天 | 360 |
| F | 一个月中的星期几 | 2（7月的第二个周三） |
| w | 一年中的一周 | 40 |
| 瓦 | 一个月中的一周 | 1 |
| A | AM/PM 标记 | 下午 |
| k | 一天中的小时 (1~24) | 24 |
| K | AM/PM 小时 (0~11) | 10 |
| z | 时区 | 东部标准时间 |
| ' | 转义文本 | 分隔符 |
| ” | 单引号 | ` |

有关操作日期的常量可用方法的完整列表，您可以参考标准 Java 文档。