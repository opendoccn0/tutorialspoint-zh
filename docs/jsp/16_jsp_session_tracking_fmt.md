# JSP - 会话跟踪

在本章中，我们将讨论 JSP 中的会话跟踪。HTTP 是一种“无状态”协议，这意味着每次客户端检索网页时，客户端都会打开与 Web 服务器的单独连接，并且服务器会自动不保留先前客户端请求的任何记录。

## 维护 Web 客户端和服务器之间的会话

现在让我们讨论一些维持 Web 客户端和 Web 服务器之间会话的选项 -

### cookie

Web 服务器可以将唯一的会话 ID 作为 cookie 分配给每个 Web 客户端，并且对于来自客户端的后续请求，可以使用接收到的 cookie 来识别它们。

这可能不是一个有效的方法，因为浏览器有时不支持 cookie。不建议使用此过程来维护会话。

### 隐藏表单字段

Web 服务器可以发送隐藏的 HTML 表单字段以及唯一的会话 ID，如下所示 -

```html
<input type = "hidden" name = "sessionid" value = "12345">
```

该条目意味着，当提交表单时，指定的名称和值将自动包含在`GET`或`POST`数据中。每次 Web 浏览器发回请求时，`session_id`值可用于跟踪不同的 Web 浏览器。

这可能是跟踪会话的有效方法，但单击常规 (`<A HREF...>`) 超文本链接不会导致表单提交，因此隐藏的表单字段也无法支持一般会话跟踪。

### 网址重写

您可以在每个 URL 的末尾附加一些额外的数据。该数据标识会话；服务器可以将该会话标识符与其存储的有关该会话的数据相关联。

例如，对于`http://tutorialspoint.com/file.htm;sessionid=12345`，会话标识符附加为`sessionid = 12345`，可以在 Web 服务器上访问该标识符以识别客户端。

URL 重写是维护会话的更好方法，并且适用于不支持 cookie 的浏览器。这里的缺点是，尽管页面是一个简单的静态 HTML 页面，但您必须动态生成每个 URL 来分配会话 ID。

## 会话对象

除了上述选项之外，JSP 还使用 servlet 提供的 `HttpSession` 接口。该接口提供了一种跨域识别用户的方法。

*   一页请求或
*   访问网站或
*   存储有关该用户的信息

默认情况下，JSP 启用会话跟踪，并且会自动为每个新客户端实例化一个新的 `HttpSession` 对象。禁用会话跟踪需要通过将页面指令会话属性设置为 `false` 来显式关闭它，如下所示 -

```jsp
<%@ page session = "false" %>
```

JSP 引擎通过隐式 `session` 对象向 JSP 作者公开 `HttpSession` 对象。由于 `session` 对象已经提供给 JSP 程序员，因此程序员可以立即开始从该对象存储和检索数据，而无需任何初始化或 `getSession()`。

以下是通过会话对象可用的重要方法的摘要 -

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | `public Object getAttribute(String name)` 该方法返回本会话中与指定名称绑定的对象，如果该名称下没有绑定任何对象，则返回 `null`。 |
| 2 | `public Enumeration getAttributeNames()` 此方法返回 `String` 对象的枚举，其中包含绑定到此会话的所有对象的名称。 |
| 3 | `public long getCreationTime()` 此方法返回创建此会话的时间，以格林威治标准时间 1970 年 1 月 1 日午夜以来的毫秒为单位。 |
| 4 | `public String getId()` 此方法返回一个字符串，其中包含分配给该会话的唯一标识符。 |
| 5 | `public long getLastAccessedTime()` 此方法返回客户端上次发送与此会话关联的请求的时间，以自格林尼治标准时间 1970 年 1 月 1 日午夜以来的毫秒数。 |
| 6 | `public int getMaxInactiveInterval()` 此方法返回 servlet 容器在客户端访问之间保持此会话打开的最大时间间隔（以秒为单位）。 |
| 7 | `public void invalidate()` 此方法使该会话无效并解除绑定到它的任何对象。 |
| 8 | `public boolean isNew()` 如果客户端尚不知道会话或客户端选择不加入会话，则此方法返回 `true`。 |
| 9 | `public void removeAttribute(String name)` 此方法从此会话中删除与指定名称绑定的对象。 |
| 10 | `public void setAttribute(String name, Object value)` 此方法使用指定的名称将对象绑定到此会话。 |
| 11 | `public void setMaxInactiveInterval(int interval)` 此方法指定 servlet 容器使该会话无效之前客户端请求之间的时间（以秒为单位）。 |

### 会话跟踪示例

此示例描述如何使用 `HttpSession` 对象查找会话的创建时间和上次访问时间。如果新会话尚不存在，我们会将其与请求关联起来。

```jsp
<%@ page import = "java.io.*,java.util.*" %>
<%
   // Get session creation time.
   Date createTime = new Date(session.getCreationTime());

   // Get last access time of this Webpage.
   Date lastAccessTime = new Date(session.getLastAccessedTime());

   String title = "Welcome Back to my website";
   Integer visitCount = new Integer(0);
   String visitCountKey = new String("visitCount");
   String userIDKey = new String("userID");
   String userID = new String("ABCD");

   // Check if this is new comer on your Webpage.
   if (session.isNew() ){
      title = "Welcome to my website";
      session.setAttribute(userIDKey, userID);
      session.setAttribute(visitCountKey,  visitCount);
   } 
   visitCount = (Integer)session.getAttribute(visitCountKey);
   visitCount = visitCount + 1;
   userID = (String)session.getAttribute(userIDKey);
   session.setAttribute(visitCountKey,  visitCount);
%>

<html>
   <head>
      <title>Session Tracking</title>
   </head>

   <body>
      <center>
         <h1>Session Tracking</h1>
      </center>

      <table border = "1" align = "center"> 
         <tr bgcolor = "#949494">
            <th>Session info</th>
            <th>Value</th>
         </tr> 
         <tr>
            <td>id</td>
            <td><% out.print( session.getId()); %></td>
         </tr> 
         <tr>
            <td>Creation Time</td>
            <td><% out.print(createTime); %></td>
         </tr> 
         <tr>
            <td>Time of Last Access</td>
            <td><% out.print(lastAccessTime); %></td>
         </tr> 
         <tr>
            <td>User ID</td>
            <td><% out.print(userID); %></td>
         </tr> 
         <tr>
            <td>Number of visits</td>
            <td><% out.print(visitCount); %></td>
         </tr> 
      </table> 

   </body>
</html>
```

现在将上述代码放入`main.jsp`中并尝试访问`http://localhost:8080/main.jsp`。运行 URL 后，您将收到以下结果 -

### 欢迎来到我的网站

**会议信息**

| 会议信息 | 价值 |
| :--- | :--- |
| ID | 0AE3EC93FF44E3C525B4351B77ABB2D5 |
| 创建时间 | 2010 年 6 月 8 日星期二 17:26:40 GMT+04:00 |
| 最后访问时间 | 2010 年 6 月 8 日星期二 17:26:40 GMT+04:00 |
| 用户身份 | A B C D |
| 访问次数 | 0 |

现在尝试第二次运行相同的 JSP，您将收到以下结果。

### 欢迎回到我的网站

**会议信息**

| 信息类型 | 价值 |
| :--- | :--- |
| ID | 0AE3EC93FF44E3C525B4351B77ABB2D5 |
| 创建时间 | 2010 年 6 月 8 日星期二 17:26:40 GMT+04:00 |
| 最后访问时间 | 2010 年 6 月 8 日星期二 17:26:40 GMT+04:00 |
| 用户身份 | A B C D |
| 访问次数 | 1 |

## 删除会话数据

当您处理完用户的会话数据后，您有多种选择 -

*   **删除特定属性** - 您可以调用 `public void removeAttribute(String name)` 方法来删​​除与特定键关联的值。
*   **删除整个会话** - 您可以调用 `public void invalidate()` 方法来丢弃整个会话。
*   **设置会话超时** - 您可以调用 `public void setMaxInactiveInterval(int Interval)` 方法来单独设置会话的超时。
*   **将用户注销** - 支持 servlet 2.4 的服务器，您可以调用 `logout` 将客户端从 Web 服务器注销并使属于所有用户的所有会话无效。
*   **web.xml 配置** - 如果您使用 Tomcat，除了上述方法之外，您还可以在 `web.xml` 文件中配置会话超时，如下所示。

```xml
<session-config>
   <session-timeout>15</session-timeout>
</session-config>
```

超时以分钟表示，并覆盖 Tomcat 中默认的 30 分钟超时。

Servlet 中的 `getMaxInactiveInterval()` 方法返回该会话的超时时间（以秒为单位）。因此，如果您的会话在 `web.xml` 中配置为 15 分钟，则 `getMaxInactiveInterval()` 将返回 900。