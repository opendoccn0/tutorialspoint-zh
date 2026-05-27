# Spring MVC - 资源包视图解析器示例

`ResourceBundleViewResolver` 用于使用属性文件中定义的视图 bean 来解析视图名称。以下示例演示如何使用 Spring Web MVC 框架使用 `ResourceBundleViewResolver`。

## TestWeb-servlet.xml 配置

```xml
<bean class = "org.springframework.web.servlet.view.ResourceBundleViewResolver">
   <property name = "basename" value = "views" />
</bean>
```

这里，`basename` 是指承载视图的资源包的名称。资源包的默认名称是 `views.properties`，可以使用 `basename` 属性覆盖它。

## 视图属性文件

```properties
hello.(class) = org.springframework.web.servlet.view.JstlView
hello.url = /WEB-INF/jsp/hello.jsp
```

例如，使用上面的配置，如果 URI - `/hello` 被请求时，`DispatcherServlet` 会将请求转发到由 `views.properties` 中的 bean `hello` 定义的 `hello.jsp`。

这里，“hello”是要匹配的视图名称。而 `class` 指的是视图类型，而 URL 是视图的位置。

首先，让我们准备好一个可用的 Eclipse IDE，并考虑以下步骤来使用 Spring Web 框架开发基于动态表单的 Web 应用程序。

| 步骤 | 描述 |
| :--- | :--- |
| 1 | 按照 Spring MVC - Hello World 章节中的说明，在 `com.tutorialspoint` 包下创建一个名为 `TestWeb` 的项目。 |
| 2 | 在 `com.tutorialspoint` 包下创建一个 Java 类 `HelloController`。 |
| 3 | 在 `jsp` 子文件夹下创建一个视图文件 `hello.jsp`。 |
| 4 | 在 `src` 文件夹下创建属性文件 `views.properties`。 |
| 5 | 下载 JSTL 库 [jstl.jar](https://mvnrepository.com/artifact/javax.servlet/jstl/1.2)。将其放入您的 `CLASSPATH` 中。 |
| 6 | 最后一步是创建源文件和配置文件的内容并导出应用程序，如下所述。 |

## HelloController.java

```java
package com.tutorialspoint;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.ui.ModelMap;

@Controller
@RequestMapping("/hello")
public class HelloController{

   @RequestMapping(method = RequestMethod.GET)
   public String printHello(ModelMap model) {
      model.addAttribute("message", "Hello Spring MVC Framework!");

      return "hello";
   }

}
```

## TestWeb-servlet.xml

```xml
<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:context = "http://www.springframework.org/schema/context"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "
   http://www.springframework.org/schema/beans     
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd
   http://www.springframework.org/schema/context 
   http://www.springframework.org/schema/context/spring-context-3.0.xsd">

   <context:component-scan base-package = "com.tutorialspoint" />

   <bean class = "org.springframework.web.servlet.view.ResourceBundleViewResolver">
      <property name = "basename" value = "views" />
   </bean>
</beans>
```

## 视图属性文件

```properties
hello.(class) = org.springframework.web.servlet.view.JstlView
hello.url = /WEB-INF/jsp/hello.jsp
```

## hello.jsp

```jsp
<%@ page contentType="text/html; charset=UTF-8" %>
<html>
   <head>
      <title>Hello World</title>
   </head>
   <body>
      <h2>${message}</h2>
   </body>
</html>
```

创建源文件和配置文件后，导出您的应用程序。右键单击您的应用程序，使用 `Export → WAR File` 选项并将 `HelloWeb.war` 文件保存在 Tomcat 的 `webapps` 文件夹中。

现在，启动 Tomcat 服务器并确保您能够使用标准浏览器从 `webapps` 文件夹访问其他网页。尝试访问 URL - `http://localhost:8080/HelloWeb/hello`，如果 Spring Web 应用程序一切正常，我们将看到以下屏幕。

![Spring内部资源视图解析器](img/21599e396a48acf45aa7d3e1414f608f.png)