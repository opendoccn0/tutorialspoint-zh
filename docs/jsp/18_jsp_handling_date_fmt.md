# JSP - 处理日期

在本章中，我们将讨论如何在 JSP 中处理数据。使用 JSP 最重要的优点之一是您可以使用核心 Java 中可用的所有方法。我们将带您了解`java.util`包中提供的`Date`类；该类封装了当前日期和时间。

`Date`类支持两个构造函数。第一个构造函数使用当前日期和时间初始化对象。

```
Date( )
```

以下构造函数接受一个参数，该参数等于自 1970 年 1 月 1 日午夜以来经过的毫秒数。

```
Date(long millisec)
```

一旦有了可用的`Date`对象，您就可以调用以下任何支持方法来处理日期：

| 编号 | 方法与说明 |
| :--- | :--- |
| 1 | `boolean after(Date date)` 如果调用的`Date`对象包含晚于`date`指定的日期，则返回`true`，否则返回`false`。 |
| 2 | `boolean before(Date date)` 如果调用的`Date`对象包含早于`date`指定的日期，则返回`true`，否则返回`false`。 |
| 3 | `Object clone()` 复制调用的`Date`对象。 |
| 4 | `int compareTo(Date date)` 将调用对象的值与`date`的值进行比较。如果值相等则返回 0。如果调用对象早于`date`，则返回负值。如果调用对象晚于`date`，则返回正值。 |
| 5 | `int compareTo(Object obj)` 如果`obj`属于`Date`类，则操作与`compareTo(Date)`相同。否则，它会抛出`ClassCastException`。 |
| 6 | `boolean equals(Object date)` 如果调用的`Date`对象包含与`date`指定的时间和日期相同的时间和日期，则返回`true`，否则返回`false`。 |
| 7 | `long getTime()` 返回自 1970 年 1 月 1 日以来经过的毫秒数。 |
| 8 | `int hashCode()` 返回调用对象的哈希码。 |
| 9 | `void setTime(long time)` 设置`time`指定的时间和日期，它表示从 1970 年 1 月 1 日午夜开始经过的时间（以毫秒为单位）。 |
| 10 | `String toString()` 将调用的`Date`对象转换为字符串并返回结果。 |

## 获取当前日期和时间

使用 JSP 程序，可以很容易地获取当前的日期和时间。您可以使用简单的`Date`对象和`toString()`方法来打印当前日期和时间，如下所示：

```
<%@ page import = "java.io.*,java.util.*, javax.servlet.*" %>

<html>
   <head>
      <title>Display Current Date & Time</title>
   </head>

   <body>
      <center>
         <h1>Display Current Date & Time</h1>
      </center>
      <%
         Date date = new Date();
         out.print( "<h2 align = \"center\">" +date.toString()+"</h2>");
      %>
   </body>
</html>
```

现在让我们将代码保留在`CurrentDate.jsp`中，然后使用 URL `http://localhost:8080/CurrentDate.jsp`调用此 JSP。您将收到以下结果：

```
Display Current Date & Time
Mon Jun 21 21:46:49 GMT+04:00 2010
```

使用 URL `http://localhost:8080/CurrentDate.jsp`刷新页面。每次刷新时，您都会发现几秒钟的差异。

## 日期比较

正如前面几节所讨论的，您可以在 JSP 脚本中使用所有可用的 Java 方法。如果您需要比较两个日期，请考虑以下方法：

*   您可以使用`getTime()`方法获取这两个对象自 1970 年 1 月 1 日午夜以来经过的毫秒数，然后比较这两个值。
*   您可以使用`before()`、`after()`和`equals()`方法，因为该月的 12 号在 18 号之前；例如，`new Date(99, 2, 12).before(new Date (99, 2, 18))`返回`true`。
*   您可以使用`compareTo()`方法；该方法由`Comparable`接口定义并由`Date`实现。

## 使用 SimpleDateFormat 格式化日期

`SimpleDateFormat`是一个具体类，用于以区域设置敏感的方式格式化和解析日期。`SimpleDateFormat`允许您首先选择任何用户定义的日期时间格式模式。

让我们将上面的例子修改如下：

```
<%@ page import = "java.io.*,java.util.*" %>
<%@ page import = "javax.servlet.*,java.text.*" %>

<html>
   <head>
      <title>Display Current Date & Time</title>
   </head>

   <body>
      <center>
         <h1>Display Current Date & Time</h1>
      </center>
      <%
         Date dNow = new Date( );
         SimpleDateFormat ft = 
         new SimpleDateFormat ("E yyyy.MM.dd 'at' hh:mm:ss a zzz");
         out.print( "<h2 align=\"center\">" + ft.format(dNow) + "</h2>");
      %>
   </body>
</html>
```

再次编译上述 servlet，然后使用 URL `http://localhost:8080/CurrentDate`调用该 servlet。您将收到以下结果：

```
Display Current Date & Time
Mon 2010.06.21 at 10:06:44 PM GMT+04:00
```

## 简单的 DateFormat 格式代码

要指定时间格式，请使用时间模式字符串。在此模式中，所有 ASCII 字母都保留为模式字母，定义如下：

| 字符 | 描述 | 例子 |
| :--- | :--- | :--- |
| G | 时代代号 | AD |
| y | 四位数年份 | 2001 |
| M | 一年中的月份 | July 或 07 |
| d | 一个月中的某一天 | 10 |
| H | AM/PM 时间 (1~12) | 2 |
| H | 一天中的小时（0~23） | 22 |
| m | 小时中的分钟 | 30 |
| s | 分钟内的秒数 | 55 |
| S | 毫秒 | 234 |
| E | 一周中的某一天 | Tuesday |
| D | 一年中的某一天 | 360 |
| F | 一个月中的星期几 | 2（7月的第二个周三） |
| w | 一年中的一周 | 40 |
| W | 一个月中的一周 | |
| A | AM/PM 标记 | PM |
| k | 一天中的小时 (1~24) | 24 |
| K | AM/PM 小时 (0~11) | 0 |
| z | 时区 | Eastern Standard Time |
| ' | 转义文本 | 分隔符 |
| '' | 单引号 | ` |

有关操作日期的常量可用方法的完整列表，您可以参考标准 Java 文档。