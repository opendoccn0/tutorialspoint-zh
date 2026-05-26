# Servlet - 表单数据

当您需要将一些信息从浏览器传递到 Web 服务器并最终传递到后端程序时，您一定遇到过很多情况。浏览器使用两种方法将此信息传递给 Web 服务器。这些方法是 GET 方法和 POST 方法。

## 获取方法

GET 方法发送附加到页面请求的编码用户信息。页面和编码信息由`?`分隔（问号）符号如下 -

```
http://www.test.com/hello?key1 = value1&key2 = value2
```

GET 方法是从浏览器向 Web 服务器传递信息的默认方法，它会生成一个长字符串，显示在浏览器的 Location:box 中。如果您有密码或其他敏感信息要传递到服务器，切勿使用 GET 方法。GET 方法有大小限制：请求字符串中只能使用 1024 个字符。

此信息使用 `QUERY_STRING` 标头传递，并且可通过 `QUERY_STRING` 环境变量访问，Servlet 使用`doGet()`方法处理此类请求。

## 邮寄方式

通常，将信息传递给后端程序的更可靠的方法是 POST 方法。这以与 GET 方法完全相同的方式打包信息，但不是在 `?` 之后将其作为文本字符串发送（问号），在 URL 中作为单独的消息发送。该消息以标准输入的形式到达后端程序，您可以对其进行解析并用于处理。Servlet 使用`doPost()`方法处理此类请求。

## 使用Servlet读取表单数据

Servlet 根据情况使用以下方法自动处理表单数据解析 -

*   `getParameter()` - 您调用 `request.getParameter()` 方法来获取表单参数的值。

*   `getParameterValues()` - 如果参数出现多次并返回多个值（例如复选框），则调用此方法。

*   `getParameterNames()` - 如果您想要当前请求中所有参数的完整列表，请调用此方法。

## 使用 URL 的 GET 方法示例

这是一个简单的 URL，它将使用 GET 方法将两个值传递给 `HelloForm` 程序。

```
http://localhost:8080/HelloForm?first_name = ZARA&last_name = ALI
```

下面给出的是`HelloForm.java` servlet 程序，用于处理 Web 浏览器给出的输入。我们将使用`getParameter()`方法，这使得访问传递的信息变得非常容易 -

```java
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class HelloForm extends HttpServlet {

   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Using GET Method to Read Form Data";
      String docType =
         "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
            "<head><title>" + title + "</title></head>\n" +
            "<body bgcolor = \"#f0f0f0\">\n" +
               "<h1 align = \"center\">" + title + "</h1>\n" +
               "<ul>\n" +
                  "  <li><b>First Name</b>: "
                  + request.getParameter("first_name") + "\n" +
                  "  <li><b>Last Name</b>: "
                  + request.getParameter("last_name") + "\n" +
               "</ul>\n" +
            "</body>" +
         "</html>"
      );
   }
}
```

假设您的环境设置正确，请按如下方式编译 `HelloForm.java` -

```
$ javac HelloForm.java
```

如果一切顺利，上面的编译将生成`HelloForm.class`文件。接下来，您必须将此类文件复制到 `<Tomcat-installationdirectory>/webapps/ROOT/WEB-INF/classes` 中，并在位于 `<Tomcat-installation-directory>/webapps/ROOT/WEB-INF` 的`web.xml`文件中创建以下条目信息 -

```xml
<servlet>
   <servlet-name>HelloForm</servlet-name>
   <servlet-class>HelloForm</servlet-class>
</servlet>

<servlet-mapping>
   <servlet-name>HelloForm</servlet-name>
   <url-pattern>/HelloForm</url-pattern>
</servlet-mapping>
```

现在在浏览器的 Location: 框中输入`http://localhost:8080/HelloForm?first_name=ZARA&last_name=ALI`并确保在浏览器中触发上述命令之前已经启动了 tomcat 服务器。这将产生以下结果 -

```
Using GET Method to Read Form Data

First Name: ZARA
Last Name: ALI
```

## 使用表单的 GET 方法示例

这是一个简单的示例，它使用 HTML FORM 和提交按钮传递两个值。我们将使用相同的 Servlet `HelloForm` 来处理此输入。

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

将此 HTML 保存在文件 `Hello.htm` 中，并将其放在 `<Tomcat-installationdirectory>/webapps/ROOT` 目录中。当您访问`http://localhost:8080/Hello.htm`时，以下是上述表单的实际输出。

尝试输入名字和姓氏，然后单击提交按钮以在运行 tomcat 的本地计算机上查看结果。根据提供的输入，它将生成与上面示例中提到的类似的结果。

## 使用表单的 POST 方法示例

让我们对上面的 servlet 做一些修改，以便它可以处理 GET 以及 POST 方法。下面是`HelloForm.java` servlet 程序，用于使用 GET 或 POST 方法处理 Web 浏览器给出的输入。

```java
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class HelloForm extends HttpServlet {

   // Method to handle GET method request.
   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Using GET Method to Read Form Data";
      String docType =
         "<!doctype html public \"-//w3c//dtd html 4.0 " +
         "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
            "<head><title>" + title + "</title></head>\n" +
            "<body bgcolor = \"#f0f0f0\">\n" +
               "<h1 align = \"center\">" + title + "</h1>\n" +
               "<ul>\n" +
                  "  <li><b>First Name</b>: "
                  + request.getParameter("first_name") + "\n" +
                  "  <li><b>Last Name</b>: "
                  + request.getParameter("last_name") + "\n" +
               "</ul>\n" +
            "</body>"
         "</html>"
      );
   }

   // Method to handle POST method request.
   public void doPost(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      doGet(request, response);
   }
}
```

现在编译并部署上述 Servlet，并使用 `Hello.htm` 和 POST 方法对其进行测试，如下所示 -

```html
<html>
   <body>
      <form action = "HelloForm" method = "POST">
         First Name: <input type = "text" name = "first_name">
         <br />
         Last Name: <input type = "text" name = "last_name" />
         <input type = "submit" value = "Submit" />
      </form>
   </body>
</html>
```

以下是上述表单的实际输出，尝试输入名字和姓氏，然后单击提交按钮以在运行 tomcat 的本地计算机上查看结果。

根据提供的输入，它将生成与上述示例中提到的类似的结果。

## 将复选框数据传递给 Servlet 程序

当需要选择多个选项时，请使用复选框。

以下是示例 HTML 代码 `CheckBox.htm`，用于具有两个复选框的表单

```html
<html>
   <body>
      <form action = "CheckBox" method = "POST" target = "_blank">
         <input type = "checkbox" name = "maths" checked = "checked" /> Maths
         <input type = "checkbox" name = "physics"  /> Physics
         <input type = "checkbox" name = "chemistry" checked = "checked" /> 
                                          Chemistry
         <input type = "submit" value = "Select Subject" />
      </form>
   </body>
</html>
```

这段代码的结果是以下形式

下面给出的是`CheckBox.java` servlet 程序，用于处理 Web 浏览器为复选框按钮提供的输入。

```java
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

// Extend HttpServlet class
public class CheckBox extends HttpServlet {

   // Method to handle GET method request.
   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Reading Checkbox Data";
      String docType =
         "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
            "<head><title>" + title + "</title></head>\n" +
            "<body bgcolor = \"#f0f0f0\">\n" +
               "<h1 align = \"center\">" + title + "</h1>\n" +
               "<ul>\n" +
                  "  <li><b>Maths Flag : </b>: "
                  + request.getParameter("maths") + "\n" +
                  "  <li><b>Physics Flag: </b>: "
                  + request.getParameter("physics") + "\n" +
                  "  <li><b>Chemistry Flag: </b>: "
                  + request.getParameter("chemistry") + "\n" +
               "</ul>\n" +
            "</body>"
         "</html>"
      );
   }

   // Method to handle POST method request.
   public void doPost(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      doGet(request, response);
   }
}
```

对于上面的示例，它将显示以下结果 -

```
Reading Checkbox Data

Maths Flag : : on
Physics Flag: : null
Chemistry Flag: : on
```

## 读取所有表单参数

以下是使用`HttpServletRequest`的`getParameterNames()`方法读取所有可用表单参数的通用示例。此方法返回一个枚举，其中包含未指定顺序的参数名称。

一旦我们有了一个枚举，我们就可以以标准方式循环枚举，使用`hasMoreElements()`方法来确定何时停止并使用`nextElement()`方法来获取每个参数名称。

### 代码示例

```java
// Import required java libraries
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.util.*;

// Extend HttpServlet class
public class ReadParams extends HttpServlet {

   // Method to handle GET method request.
   public void doGet(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      // Set response content type
      response.setContentType("text/html");

      PrintWriter out = response.getWriter();
      String title = "Reading All Form Parameters";
      String docType =
         "<!doctype html public \"-//w3c//dtd html 4.0 " + "transitional//en\">\n";

      out.println(docType +
         "<html>\n" +
         "<head><title>" + title + "</title></head>\n" +
         "<body bgcolor = \"#f0f0f0\">\n" +
         "<h1 align = \"center\">" + title + "</h1>\n" +
         "<table width = \"100%\" border = \"1\" align = \"center\">\n" +
         "<tr bgcolor = \"#949494\">\n" +
            "<th>Param Name</th>"
            "<th>Param Value(s)</th>\n"+
         "</tr>\n"
      );

      Enumeration paramNames = request.getParameterNames();

      while(paramNames.hasMoreElements()) {
         String paramName = (String)paramNames.nextElement();
         out.print("<tr><td>" + paramName + "</td>\n<td>");
         String[] paramValues = request.getParameterValues(paramName);

         // Read single valued data
         if (paramValues.length == 1) {
            String paramValue = paramValues[0];
            if (paramValue.length() == 0)
               out.println("<i>No Value</i>");
               else
               out.println(paramValue);
         } else {
            // Read multiple valued data
            out.println("<ul>");

            for(int i = 0; i < paramValues.length; i++) {
               out.println("<li>" + paramValues[i]);
            }
            out.println("</ul>");
         }
      }
      out.println("</tr>\n</table>\n</body></html>");
   }

   // Method to handle POST method request.
   public void doPost(HttpServletRequest request, HttpServletResponse response)
      throws ServletException, IOException {

      doGet(request, response);
   }
}
```

### 调用示例

现在，尝试使用以下形式的上述 Servlet：

```html
<html>
   <body>
      <form action = "ReadParams" method = "POST" target = "_blank">
         <input type = "checkbox" name = "maths" checked = "checked" /> Maths
         <input type = "checkbox" name = "physics"  /> Physics
         <input type = "checkbox" name = "chemistry" checked = "checked" /> Chem
         <input type = "submit" value = "Select Subject" />
      </form>
   </body>
</html>
```

### 输出结果

现在使用上述形式调用 Servlet 将生成以下结果：

```
Reading All Form Parameters

 Param Name |
 Param Value(s) |

 maths |
 on |

 chemistry |
 on |

```

您可以尝试上述 Servlet 来读取具有其他对象（如文本框、单选按钮或下拉框等）的任何其他表单的数据。