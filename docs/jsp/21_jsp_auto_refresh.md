# JSP - 自动刷新

* * *

在本章中，我们将讨论 JSP 中的自动刷新。考虑一个显示实时游戏得分或股票市场状态或货币兑换比率的网页。对于所有此类类型的页面，您需要使用浏览器的刷新或重新加载按钮定期刷新网页。

JSP 为您提供了一种机制，可以使网页在给定的时间间隔后自动刷新，从而使这项工作变得容易。

刷新网页的最简单方法是使用响应对象的**setIntHeader()方法。**以下是该方法的签名 -

```
public void setIntHeader(String header, int headerValue)

```

此方法将标头“Refresh”与指示时间间隔（以秒为单位）的整数值一起发送回浏览器。

## 自动页面刷新示例

在下面的示例中，我们将使用**setIntHeader()**方法来设置**刷新**头。这将有助于模拟数字时钟 -

```
<%@ page import = "java.io.*,java.util.*" %>

<html>
   <head>
      <title>Auto Refresh Header Example</title>
   </head>

   <body>
      <center>
         <h2>Auto Refresh Header Example</h2>
         <%
            // Set refresh, autoload time as 5 seconds
            response.setIntHeader("Refresh", 5);

            // Get current time
            Calendar calendar = new GregorianCalendar();
            String am_pm;

            int hour = calendar.get(Calendar.HOUR);
            int minute = calendar.get(Calendar.MINUTE);
            int second = calendar.get(Calendar.SECOND);

            if(calendar.get(Calendar.AM_PM) == 0)
               am_pm = "AM";
            else
               am_pm = "PM";
            String CT = hour+":"+ minute +":"+ second +" "+ am_pm;
            out.println("Crrent Time: " + CT + "\n");
         %>
      </center>

   </body>
</html>

```

现在将上述代码放入**main.jsp**中并尝试访问它。这将每 5 秒显示一次当前系统时间，如下所示。只需运行 JSP 并等待查看结果 -

```
Auto Refresh Header Example
Current Time is: 9:44:50 PM

```