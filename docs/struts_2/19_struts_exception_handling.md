# Struts 2 - 异常处理

* * *

**Struts**提供了一种更简单的方法来处理未捕获的异常并将用户重定向到专用的错误页面。您可以轻松配置 Struts，为不同的异常提供不同的错误页面。

Struts 通过使用“异常”拦截器使异常处理变得容易。“异常”拦截器作为默认堆栈的一部分包含在内，因此您无需执行任何额外操作来配置它。它开箱即用，可供您使用。

让我们看一个简单的 Hello World 示例，在 HelloWorldAction.java 文件中进行一些修改。**在这里，我们故意在HelloWorldAction**操作代码中引入了 NullPointer 异常。

```
package com.tutorialspoint.struts2;

import com.opensymphony.xwork2.ActionSupport;

public class HelloWorldAction extends ActionSupport{
   private String name;

   public String execute(){
      String x = null;
      x = x.substring(0);
      return SUCCESS;
   }

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }
}

```

**让我们保留HelloWorld.jsp**的内容如下 -

```
<%@ page contentType = "text/html; charset = UTF-8" %>
<%@ taglib prefix = "s" uri = "/struts-tags" %>

<html>
   <head>
      <title>Hello World</title>
   </head>

   <body>
      Hello World, <s:property value = "name"/>
   </body>
</html>

```

**以下是index.jsp**的内容 -

```
<%@ page language = "java" contentType = "text/html; charset = ISO-8859-1"
   pageEncoding = "ISO-8859-1"%>
<%@ taglib prefix = "s" uri = "/struts-tags"%>
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" 
   "http://www.w3.org/TR/html4/loose.dtd">

<html>
   <head>
      <title>Hello World</title>
   </head>

   <body>
      <h1>Hello World From Struts2</h1>
      <form action = "hello">
         <label for = "name">Please enter your name</label><br/>
         <input type = "text" name = "name"/>
         <input type = "submit" value = "Say Hello"/>
      </form>
   </body>
</html>

```

你的**struts.xml**应该看起来像 -

```
<?xml version = "1.0" Encoding = "UTF-8"?>
<!DOCTYPE struts PUBLIC
   "-//Apache Software Foundation//DTD Struts Configuration 2.0//EN"
   "http://struts.apache.org/dtds/struts-2.0.dtd">
<struts>
   <constant name = "struts.devMode" value = "true" />
   <package name = "helloworld" extends = "struts-default">

      <action name = "hello" 
         class = "com.tutorialspoint.struts2.HelloWorldAction" 
         method = "execute">
         <result name = "success">/HelloWorld.jsp</result>
      </action>

   </package>
</struts>

```

现在右键单击项目名称，然后单击**“导出”>“WAR 文件”**以创建一个 War 文件。然后将此 WAR 部署到 Tomcat 的 webapps 目录中。最后，启动 Tomcat 服务器并尝试访问 URL **http://localhost:8080/HelloWorldStruts2/index.jsp**。这将产生以下屏幕 -

![你好世界输入](img/53f50e6ed44a5349aaa128c50effacf7.png)

输入值“Struts2”并提交页面。您应该看到以下页面 -

![异常输出](img/75c1a7f5625b4b8e198f7f9c3a27c3de.png)

如上面的例子所示，默认的异常拦截器在处理异常方面做得很好。

现在让我们为异常创建一个专用的错误页面。创建一个名为**Error.jsp**的文件，其中包含以下内容 -

```
<%@ page language = "java" contentType = "text/html; charset = ISO-8859-1"
	pageEncoding = "ISO-8859-1"%>
<%@ taglib prefix = "s" uri = "/struts-tags"%>
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" 
   "http://www.w3.org/TR/html4/loose.dtd">

<html>
   <head>
      <title></title>
   </head>

   <body>
      This is my custom error page
   </body>
</html>

```

现在让我们将 Struts 配置为在发生异常时使用此错误页面。让我们修改**struts.xml**如下 -

```
<?xml version = "1.0" Encoding = "UTF-8"?>
<!DOCTYPE struts PUBLIC
   "-//Apache Software Foundation//DTD Struts Configuration 2.0//EN"
   "http://struts.apache.org/dtds/struts-2.0.dtd">
<struts>
   <constant name = "struts.devMode" value = "true" />
   <package name = "helloworld" extends = "struts-default">

      <action name = "hello" 
         class = "com.tutorialspoint.struts2.HelloWorldAction" 
         method = "execute">
         <exception-mapping exception = "java.lang.NullPointerException"
         result = "error" />
         <result name = "success">/HelloWorld.jsp</result>
         <result name = "error">/Error.jsp</result>
      </action>

   </package>
</struts>

```

如上面的示例所示，现在我们已将 Struts 配置为使用专用的 Error.jsp 来处理 NullPointerException。如果您现在重新运行该程序，您现在将看到以下输出 -

![你好世界输出](img/443795037b0141d0bddc30fd67f46c3a.png)

除此之外，Struts2框架还带有一个“logging”拦截器来记录异常。通过启用记录器记录未捕获的异常，我们可以轻松查看堆栈跟踪并找出问题所在

## 全局异常映射

我们已经看到了如何处理特定于操作的异常。我们可以全局设置一个例外，该例外将适用于所有操作。例如，要捕获相同的 NullPointerException 异常，我们可以在 <package...> 标记内添加**<global-exception-mappings...>**标记，并且应将其 <result...> 标记添加在 <action.. struts.xml 文件中的 .> 标记如下 -

```
<?xml version = "1.0" Encoding = "UTF-8"?>
<!DOCTYPE struts PUBLIC
   "-//Apache Software Foundation//DTD Struts Configuration 2.0//EN"
   "http://struts.apache.org/dtds/struts-2.0.dtd">
<struts>
   <constant name = "struts.devMode" value = "true" />
   <package name = "helloworld" extends = "struts-default">
      <global-exception-mappings>
         <exception-mapping exception = "java.lang.NullPointerException"
         result = "error" />
      </global-exception-mappings>

      <action name = "hello" 
         class = "com.tutorialspoint.struts2.HelloWorldAction" 
         method = "execute">
         <result name = "success">/HelloWorld.jsp</result>
         <result name = "error">/Error.jsp</result>
      </action>

   </package>
</struts>

```