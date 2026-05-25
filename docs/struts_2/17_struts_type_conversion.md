# Struts 2 - 类型转换

* * *

HTTP 请求上的所有内容都被协议视为**字符串。**这包括数字、布尔值、整数、日期、小数和其他所有内容。然而，在 Struts 类中，您可以拥有任何数据类型的属性。

Struts 如何为您自动装配属性？

**Struts**在幕后使用各种类型转换器来完成繁重的工作。

例如，如果您的 Action 类中有一个整数属性，Struts 会自动将请求参数转换为整数属性，而无需您执行任何操作。默认情况下，Struts 附带了许多类型转换器

如果您使用下面列出的任何转换器，那么您无需担心 -

*   整数、浮点、双精度、小数
*   日期和日期时间
*   数组和集合
*   枚举
*   布尔值
*   大十进制

有时，当您使用自己的数据类型时，有必要添加自己的转换器，以使 Struts 知道如何在显示之前转换这些值。考虑以下 POJO 类**Environment.java**。

```
package com.tutorialspoint.struts2;

public class Environment {
   private String name;

   public  Environment(String name) {
      this.name = name;
   }

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }
}

```

这是一个非常简单的类，有一个名为**name**的属性，所以这个类没有什么特别的。让我们创建另一个包含系统信息的类 - **SystemDetails.java**。

为了本练习的目的，我将环境硬编码为“开发”，将操作系统硬编码为“Windows XP SP3”。

在实时项目中，您可以从系统配置中获取此信息。

让我们有以下动作类 -

```
package com.tutorialspoint.struts2;
import com.opensymphony.xwork2.ActionSupport;

public class SystemDetails extends ActionSupport {
   private Environment environment = new Environment("Development");
   private String operatingSystem = "Windows XP SP3";

   public String execute() {
      return SUCCESS;
   }

   public Environment getEnvironment() {
      return environment;
   }

   public void setEnvironment(Environment environment) {
      this.environment = environment;
   }

   public String getOperatingSystem() {
      return operatingSystem;
   }

   public void setOperatingSystem(String operatingSystem) {
      this.operatingSystem = operatingSystem;
   }
}

```

接下来，让我们创建一个简单的 JSP 文件**System.jsp**来显示环境和操作系统信息。

```
<%@ page language = "java" contentType = "text/html; charset = ISO-8859-1"
pageEncoding = "ISO-8859-1"%>
<%@ taglib prefix = "s" uri = "/struts-tags"%>
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" 
   "http://www.w3.org/TR/html4/loose.dtd">

<html>
   <head>
      <title>System Details</title>
   </head>

   <body>
      Environment: <s:property value = "environment"/><br/>
      Operating System:<s:property value = "operatingSystem"/>
   </body>
</html>

```

让我们使用**struts.xml将****system.jsp**和**SystemDetails.java**类连接在一起。

 **SystemDetails 类有一个简单的execute() 方法，该方法返回字符串“ **SUCCESS** ”。

```
<?xml version = "1.0" Encoding = "UTF-8"?>
<!DOCTYPE struts PUBLIC
   "-//Apache Software Foundation//DTD Struts Configuration 2.0//EN"
   "http://struts.apache.org/dtds/struts-2.0.dtd">

<struts>
   <constant name = "struts.devMode" value = "true" />
   <package name = "helloworld" extends = "struts-default">

      <action name = "system" 
            class = "com.tutorialspoint.struts2.SystemDetails" 
            method = "execute">
         <result name = "success">/System.jsp</result>
      </action>
   </package>
</struts>

```

*   右键单击项目名称，然后单击**“导出”>“WAR 文件”**以创建 War 文件。

*   然后将此 WAR 部署到 Tomcat 的 webapps 目录中。

*   最后，启动 Tomcat 服务器并尝试访问 URL **http://localhost:8080/HelloWorldStruts2/system.action**。这将产生以下屏幕 -

![系统信息](img/2bc1e109ffb9d31e42f8ad2ae2f9f2fe.png)

上面的输出有什么问题？Struts知道如何显示和转换字符串“Windows XP SP3”和其他内置数据类型，但它不知道如何处理**Environment**类型的属性。它只是在类上调用**toString()方法**

为了解决这个问题，现在让我们为环境类创建并注册一个简单的**TypeConverter 。**

使用以下内容创建一个名为**EnvironmentConverter.java的类。**

```
package com.tutorialspoint.struts2;

import java.util.Map;
import org.apache.struts2.util.StrutsTypeConverter;

public class EnvironmentConverter extends StrutsTypeConverter {
   @Override
   public Object convertFromString(Map context, String[] values, Class clazz) {
      Environment env = new Environment(values[0]);
      return env;
   }

   @Override
   public String convertToString(Map context, Object value) {
      Environment env  = (Environment) value;
      return env == null ? null : env.getName();
   }	
}

```

EnvironmentConverter扩展了**StrutsTypeConverter类，并通过重写两个方法（** **convertFromString()**和**ConvertToString()）告诉 Struts 如何将****环境**转换为字符串，反之亦然。

 ******现在让我们在应用程序中使用此转换器之前注册它。有两种方法可以注册转换器。

如果转换器仅在特定操作中使用，那么您必须创建一个属性文件，该文件需要命名为**'[action-class]'converstion.properties**。

**在我们的例子中，我们创建一个名为SystemDetails-converstion.properties**的文件，其中包含以下注册条目 -

```
environment = com.tutorialspoint.struts2.EnvironmentConverter

```

**在上面的示例中，“environment”是SystemDetails.java**类中的属性名称，我们告诉 Struts 使用**EnvironmentConverter**与该属性进行相互转换。

但是，我们不打算这样做，而是要全局注册此转换器，以便可以在整个应用程序中使用它。为此，请使用以下行在**WEBINF/classes**文件夹中创建一个名为**xwork-conversion.properties的属性文件**

 **```
com.tutorialspoint.struts2.Environment = \
   com.tutorialspoint.struts2.EnvironmentConverter

```

这只是在全局注册转换器，以便**Struts**每次遇到Environment类型的对象时都可以自动进行转换。现在，如果您重新编译并重新运行该程序，那么您将获得更好的输出，如下所示 -

![系统信息](img/28a6136a713cadaab01147044bddbdd9.png)

显然，现在结果会更好，这意味着我们的 Struts 转换器工作正常。

您可以通过这种方式创建多个转换器并注册它们以根据您的要求使用。**********