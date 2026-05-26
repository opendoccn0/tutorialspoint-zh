# Servlet - Cookie 处理

Cookie 是存储在客户端计算机上的文本文件，保留它们用于各种信息跟踪目的。Java Servlet 透明地支持 HTTP cookie。

识别回访用户涉及三个步骤：

*   服务器脚本向浏览器发送一组 cookie。例如姓名、年龄或身份证号码等。
*   浏览器将此信息存储在本地计算机上以供将来使用。
*   当下次浏览器向 Web 服务器发送任何请求时，它会将这些 Cookie 信息发送到服务器，服务器使用该信息来识别用户。

本章将教您如何设置或重置 cookie、如何访问它们以及如何删除它们。

## Cookie 的解剖

Cookie 通常设置在 HTTP 标头中（尽管 JavaScript 也可以直接在浏览器上设置 Cookie）。设置 cookie 的 servlet 可能会发送如下所示的标头：

```
HTTP/1.1 200 OK
Date: Fri, 04 Feb 2000 21:03:38 GMT
Server: Apache/1.3.9 (UNIX) PHP/4.0b3
Set-Cookie: name = xyz; expires = Friday, 04-Feb-07 22:03:38 GMT; 
   path = /; domain = tutorialspoint.com
Connection: close
Content-Type: text/html
```

如您所见，`Set-Cookie` 标头包含名称值对、GMT 日期、路径和域。名称和值将进行 URL 编码。过期字段指示浏览器在给定的时间和日期之后“忘记”cookie。

如果浏览器配置为存储 cookie，它将保留此信息直至到期日期。如果用户将浏览器指向与 cookie 的路径和域匹配的任何页面，它将将该 cookie 重新发送到服务器。浏览器的标题可能看起来像这样：

```
GET / HTTP/1.0
Connection: Keep-Alive
User-Agent: Mozilla/4.6 (X11; I; Linux 2.2.6-15apmac ppc)
Host: zink.demon.co.uk:1126
Accept: image/gif, */*
Accept-Encoding: gzip
Accept-Language: en
Accept-Charset: iso-8859-1,*,utf-8
Cookie: name = xyz
```

然后，servlet 将通过请求方法`request.getCookies()`访问 cookie，该方法返回 `Cookie` 对象数组。

## Servlet Cookie 方法

以下是在 servlet 中操作 cookie 时可以使用的有用方法列表。

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `public void setDomain(String pattern)`<br>此方法设置 cookie 应用的域，例如 `tutorialspoint.com`。 |
| 2 | `public String getDomain()`<br>此方法获取 cookie 适用的域，例如 `tutorialspoint.com`。 |
| 3 | `public void setMaxAge(int expiry)`<br>此方法设置 cookie 过期之前应经过多长时间（以秒为单位）。如果您不设置此项，则 cookie 将仅在当前会话期间有效。 |
| 4 | `public int getMaxAge()`<br>此方法返回 cookie 的最长期限，以秒为单位指定，默认情况下，-1 表示 cookie 将持续存在，直到浏览器关闭。 |
| 5 | `public String getName()`<br>该方法返回 cookie 的名称。创建后名称不能更改。 |
| 6 | `public void setValue(String newValue)`<br>该方法设置与 cookie 关联的值。 |
| 7 | `public String getValue()`<br>此方法获取与 cookie 关联的值。 |
| 8 | `public void setPath(String uri)`<br>此方法设置此 cookie 应用的路径。如果不指定路径，则为当前页面所在目录以及所有子目录中的所有 URL 返回 cookie。 |
| 9 | `public String getPath()`<br>此方法获取此 cookie 应用的路径。 |
| 10 | `public void setSecure(boolean flag)`<br>此方法设置布尔值，指示 cookie 是否只应通过加密（即 SSL）连接发送。 |
| 11 | `public void setComment(String purpose)`<br>此方法指定描述 cookie 用途的注释。如果浏览器将 cookie 呈现给用户，则该注释很有用。 |
| 12 | `public String getComment()`<br>此方法返回描述此 cookie 用途的注释，如果 cookie 没有注释，则返回 `null`。 |

## 使用 Servlet 设置 Cookie

使用 servlet 设置 cookie 涉及三个步骤：

### (1) 创建 Cookie 对象

使用 cookie 名称和 cookie 值调用 `Cookie` 构造函数，两者都是字符串。

```java
Cookie cookie = new Cookie("key","value");
```

请记住，名称和值都不应包含空格或以下任何字符：

```
[ ] ( ) = , " / ? @ : ;
```

### (2) 设置最大期限

您使用 `setMaxAge` 来指定 cookie 的有效时间（以秒为单位）。以下将设置一个 24 小时的 cookie。

```java
cookie.setMaxAge(60 * 60 * 24); 
```

### (3) 将 Cookie 发送到 HTTP 响应标头

您可以使用 `response.addCookie` 在 HTTP 响应标头中添加 Cookie，如下所示：

```java
response.addCookie(cookie);
```

### 例子

让我们修改[表单示例](/servlets/servlets-form-data.htm)以设置名字和姓氏的 cookie。

```java
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class HelloForm extends HttpServlet {

   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      // Create cookies for first and last names.      
      Cookie firstName = new Cookie("first_name", request.getParameter("first_name"));
      Cookie lastName = new Cookie("last_name", request.getParameter("last_name"));

      // Set expiry date after 24 Hrs for both the cookies.
      firstName.setMaxAge(60*60*24);
      lastName.setMaxAge(60*60*24);

      // Add both the cookies in the response header.
      response.addCookie( firstName );
      response.addCookie( lastName );

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Setting Cookies Example";
      String docType =
         "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
            "<head>
               <title>" + title + "</title>
            </head>\n" +

            "<body bgcolor = \"#f0f0f0\">\n" +
               "<h1 align = \"center\">" + title + "</h1>\n" +
               "<ul>\n" +
                  "  <li><b>First Name</b>: "
                  + request.getParameter("first_name") + "\n" +
                  "  <li><b>Last Name</b>: "
                  + request.getParameter("last_name") + "\n" +
               "</ul>\n" +
            "</body>
         </html>"
      );
   }
}
```

编译上面的 servlet `HelloForm` 并在 `web.xml` 文件中创建适当的条目，最后尝试以下 HTML 页面来调用 servlet。

```html
<html>
   <body>
      <form action = "HelloForm" method = "GET">
         First Name: <input type = "text" name = "first_name">
         <br />
         Last Name: <input type = "text" name = "last_name" />
         <input type = "submit" value = "Submit" />
      </form>
   </body>
</html>
```

将以上 HTML 内容保存在文件 `Hello.htm` 中，并将其放在 `<Tomcat-installation-directory>/webapps/ROOT` 目录中。当您访问 `http://localhost:8080/Hello.htm` 时，以下是上述表单的实际输出。

尝试输入名字和姓氏，然后单击提交按钮。这将在您的屏幕上显示名字和姓氏，同时它会设置两个 cookie，名字和姓氏，当您下次按“提交”按钮时，它们将被传递回服务器。

下一节将向您解释如何在 Web 应用程序中访问这些 cookie。

## 使用 Servlet 读取 Cookie

要读取 cookie，您需要通过调用 `HttpServletRequest` 的 `getCookies()` 方法创建 `javax.servlet.http.Cookie` 对象的数组。然后循环遍历该数组，并使用 `getName()` 和 `getValue()` 方法来访问每个 cookie 和关联的值。

### 例子

让我们读取我们在前面的示例中设置的 cookie：

```java
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class ReadCookies extends HttpServlet {

   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      Cookie cookie = null;
      Cookie[] cookies = null;

      // Get an array of Cookies associated with this domain
      cookies = request.getCookies();

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Reading Cookies Example";
      String docType =
         "<!doctype html public \"-//w3c//dtd html 4.0 " +
         "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
         "<head><title>" + title + "</title></head>\n" +
         "<body bgcolor = \"#f0f0f0\">\n" );

      if( cookies != null ) {
         out.println("<h2> Found Cookies Name and Value</h2>");

         for (int i = 0; i < cookies.length; i++) {
            cookie = cookies[i];
            out.print("Name : " + cookie.getName( ) + ",  ");
            out.print("Value: " + cookie.getValue( ) + " <br/>");
         }
      } else {
         out.println("<h2>No cookies founds</h2>");
      }
      out.println("</body>");
      out.println("</html>");
   }
}
```

编译上面的 servlet `ReadCookies` 并在 `web.xml` 文件中创建适当的条目。如果您将 `first_name` cookie 设置为“John”，`last_name` cookie 设置为“Player”，那么运行 `http://localhost:8080/ReadCookies` 将显示以下结果：

```
 Found Cookies Name and Value
Name : first_name, Value: John 

Name : last_name,  Value: Player
```

## 使用 Servlet 删除 Cookie

删除 cookies 非常简单。如果您想删除 cookie，那么您只需执行以下三个步骤 -

*   读取已经存在的 cookie 并将其存储在 `Cookie` 对象中。

*   使用 `setMaxAge()` 方法将 cookie 期限设置为零以删除现有 cookie。

*   将此 cookie 添加回响应标头中。

### 例子

以下示例将删除名为“first_name”的现有 cookie，并且当您下次运行 `ReadCookies` servlet 时，它将返回 `first_name` 的 `null` 值。

```
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class DeleteCookies extends HttpServlet {

   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      Cookie cookie = null;
      Cookie[] cookies = null;

      // Get an array of Cookies associated with this domain
      cookies = request.getCookies();

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Delete Cookies Example";
      String docType =
         "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
         "<head><title>" + title + "</title></head>\n" +
         "<body bgcolor = \"#f0f0f0\">\n" );

      if( cookies != null ) {
         out.println("<h2> Cookies Name and Value</h2>");

         for (int i = 0; i < cookies.length; i++) {
            cookie = cookies[i];

            if((cookie.getName( )).compareTo("first_name") == 0 ) {
               cookie.setMaxAge(0);
               response.addCookie(cookie);
               out.print("Deleted cookie : " + cookie.getName( ) + "<br/>");
            }
            out.print("Name : " + cookie.getName( ) + ",  ");
            out.print("Value: " + cookie.getValue( )+" <br/>");
         }
      } else {
         out.println("<h2>No cookies founds</h2>");
      }
      out.println("</body>");
      out.println("</html>");
   }
}
```

编译上面的 servlet `DeleteCookies` 并在 `web.xml` 文件中创建适当的条目。现在运行 `http://localhost:8080/DeleteCookies` 将显示以下结果 -

```
Cookies Name and Value
Deleted cookie : first_name
Name : first_name, Value: John
Name : last_name,  Value: Player
```

现在尝试运行 `http://localhost:8080/ReadCookies`，它只会显示一个 cookie，如下所示 -

```
Found Cookies Name and Value
Name : last_name,  Value: Player
```

您可以在 Internet Explorer 中手动删除 cookie。从“工具”菜单开始，然后选择“Internet 选项”。要删除所有 cookie，请按删除 Cookie。