# JSP - 隐式对象

---

在本章中，我们将讨论 JSP 中的隐式对象。这些对象是JSP容器在每个页面中提供给开发人员的Java对象，开发人员可以直接调用它们，而无需显式声明。JSP 隐式对象也称为`预定义变量`。

下表列出了 JSP 支持的九个隐式对象：

| 编号 | 对象 | 描述 |
| :--- | :--- | :--- |
| 1 | `request` | 这是与请求关联的 `HttpServletRequest` 对象。 |
| 2 | `response` | 这是与客户端响应关联的 `HttpServletResponse` 对象。 |
| 3 | `out` | 这是用于将输出发送到客户端的 `PrintWriter` 对象。 |
| 4 | `session` | 这是与请求关联的 `HttpSession` 对象。 |
| 5 | `application` | 这是与应用程序上下文关联的 `ServletContext` 对象。 |
| 6 | `config` | 这是与页面关联的 `ServletConfig` 对象。 |
| 7 | `pageContext` | 这封装了服务器特定功能的使用，例如更高性能的 `JspWriters`。 |
| 8 | `page` | 这只是 `this` 的同义词，用于调用翻译后的 servlet 类定义的方法。 |
| 9 | `exception` | `Exception` 对象允许指定的JSP访问异常数据。 |

## 请求对象

`request` 对象是 `javax.servlet.http.HttpServletRequest` 对象的实例。每次客户端请求页面时，JSP 引擎都会创建一个新对象来表示该请求。

`request` 对象提供了获取 HTTP 标头信息的方法，包括表单数据、cookie、HTTP 方法等。

我们可以在后续章节中介绍与请求对象相关的完整方法集 - [JSP - 客户端请求](/jsp/jsp_client_request.htm)。

## 响应对象

`response` 对象是 `javax.servlet.http.HttpServletResponse` 对象的实例。正如服务器创建请求对象一样，它也创建一个对象来表示对客户端的响应。

`response` 对象还定义了处理创建新 HTTP 标头的接口。通过这个对象，JSP 程序员可以添加新的 cookie 或日期戳、HTTP 状态代码等。

我们将在后续章节中介绍与响应对象相关的完整方法集 - [JSP - 服务器响应](/jsp/jsp_server_response.htm)。

## 输出对象

`out` 隐式对象是 `javax.servlet.jsp.JspWriter` 对象的实例，用于发送响应中的内容。

根据页面是否缓冲，初始 `JspWriter` 对象的实例化方式有所不同。使用 `page` 指令的 `buffered = 'false'` 属性可以轻松关闭缓冲。

`JspWriter` 对象包含与 `java.io.PrintWriter` 类大部分相同的方法。然而，`JspWriter` 有一些额外的方法旨在处理缓冲。与 `PrintWriter` 对象不同，`JspWriter` 抛出 `IOExceptions`。

下表列出了我们将用来编写 `boolean`、`char`、`int`、`double`、`object`、`String` 等的重要方法。

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | `out.print(数据类型 dt)` 打印数据类型值 |
| 2 | `out.println(数据类型 dt)` 打印数据类型值，然后用换行符终止该行。 |
| 3 | `out.flush()` 冲洗流。 |

## 会话对象

`session` 对象是 `javax.servlet.http.HttpSession` 的实例，其行为与会话对象在 Java Servlet 下的行为完全相同。

`session` 对象用于跟踪客户端请求之间的客户端会话。我们将在后续章节中介绍会话对象的完整用法 - [JSP - 会话跟踪](/jsp/jsp_session_tracking.htm)。

## 应用对象

`application` 对象是生成的 Servlet 的 `ServletContext` 对象的直接包装器，实际上是 `javax.servlet.ServletContext` 对象的实例。

该对象是 JSP 页面整个生命周期的表示。该对象在 JSP 页面初始化时创建，并在通过 `jspDestroy()` 方法删除 JSP 页面时删除。

通过向 `application` 添加属性，您可以确保组成 Web 应用程序的所有 JSP 文件都可以访问它。

我们将在 [JSP - Hits Counter](/jsp/jsp_hits_counter.htm) 章节中检查 `application` 对象的使用。

## 配置对象

`config` 对象是 `javax.servlet.ServletConfig` 的实例，并且是生成的 servlet 的 `ServletConfig` 对象的直接包装器。

该对象允许 JSP 程序员访问 Servlet 或 JSP 引擎初始化参数，例如路径或文件位置等。

以下 `config` 方法是您可能使用过的唯一一种，并且其用法很简单：

```
config.getServletName();
```

这将返回 servlet 名称，该名称是 `WEB-INF\web.xml` 文件中定义的 `<servlet-name>` 元素中包含的字符串。

## pageContext 对象

`pageContext` 对象是 `javax.servlet.jsp.PageContext` 对象的实例。`pageContext` 对象用于表示整个 JSP 页面。

该对象旨在作为访问有关页面的信息的方法，同时避免大多数实现细节。

该对象存储对每个请求的请求和响应对象的引用。`application`、`config`、`session` 和 `out` 对象是通过访问该对象的属性来派生的。

`pageContext` 对象还包含有关向 JSP 页面发出的指令的信息，包括缓冲信息、`errorPageURL` 和页面范围。

`PageContext` 类定义了多个字段，包括 `PAGE_SCOPE`、`REQUEST_SCOPE`、`SESSION_SCOPE` 和 `APPLICATION_SCOPE`，它们标识了四个范围。它还支持 40 多个方法，其中大约一半是从 `javax.servlet.jsp.JspContext` 类继承的。

重要的方法之一是 `removeAttribute`。此方法接受一个或两个参数。例如，`pageContext.removeAttribute("attrName")` 从所有范围中删除该属性，而以下代码仅从页面范围中删除它：

```
pageContext.removeAttribute("attrName", PAGE_SCOPE);
```

`pageContext` 的使用可以查看 [JSP-文件上传](/jsp/jsp_file_uploading.htm) 章节。

## 页面对象

该对象是对页面实例的实际引用。可以将其视为代表整个 JSP 页面的对象。

`page` 对象实际上是 `this` 对象的直接同义词。

## 异常对象

`exception` 对象是一个包装器，包含从上一页抛出的异常。它通常用于生成对错误情况的适当响应。

我们将在 [JSP - 异常处理](/jsp/jsp_exception_handling.htm) 章节中介绍该对象的完整用法。