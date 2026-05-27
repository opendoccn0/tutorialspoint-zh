# Spring MVC 框架

Spring Web MVC 框架提供了模型-视图-控制器 (MVC) 架构和现成的组件，可用于开发灵活且松散耦合的 Web 应用程序。MVC 模式导致分离应用程序的不同方面（输入逻辑、业务逻辑和 UI 逻辑），同时在这些元素之间提供松散耦合。

*   模型封装了应用程序数据，通常它们由 POJO 组成。
*   视图负责渲染模型数据，通常它会生成客户端浏览器可以解释的 HTML 输出。
*   控制器负责处理用户请求并构建适当的模型并将其传递给视图进行渲染。

## 调度程序 Servlet

Spring Web 模型-视图-控制器 (MVC) 框架是围绕处理所有 HTTP 请求和响应的 `DispatcherServlet` 设计的。Spring Web MVC `DispatcherServlet` 的请求处理工作流程如下图所示：

![Spring DispatcherServlet](img/bcd9b040d97dff5ee274af7dd29553d0.png)

以下是与 `DispatcherServlet` 传入 HTTP 请求相对应的事件序列：

*   收到 HTTP 请求后，`DispatcherServlet` 查阅 `HandlerMapping` 来调用适当的 `Controller`。
*   控制器接受请求并根据使用的 GET 或 POST 方法调用适当的服务方法。服务方法将根据定义的业务逻辑设置模型数据，并将视图名称返回给 `DispatcherServlet`。
*   `DispatcherServlet` 将借助 `ViewResolver` 来拾取为请求定义的视图。
*   一旦视图完成，`DispatcherServlet` 将模型数据传递到最终在浏览器上呈现的视图。

所有上述组件，即 `HandlerMapping`、`Controller` 和 `ViewResolver` 都是 `WebApplicationContext` 的一部分，`WebApplicationContext` 是普通 `ApplicationContext` 的扩展，具有 Web 应用程序所需的一些额外功能。

## 所需配置

您需要通过使用 `web.xml` 文件中的 URL 映射来映射您希望 `DispatcherServlet` 处理的请求。以下是显示 `HelloWeb` `DispatcherServlet` 示例的声明和映射的示例：

```xml
<web-app id = "WebApp_ID" version = "2.4"
   xmlns = "http://java.sun.com/xml/ns/j2ee" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://java.sun.com/xml/ns/j2ee 
   http://java.sun.com/xml/ns/j2ee/web-app_2_4.xsd">

   <display-name>Spring MVC Application</display-name>

   <servlet>
      <servlet-name>HelloWeb</servlet-name>
      <servlet-class>
         org.springframework.web.servlet.DispatcherServlet
      </servlet-class>
      <load-on-startup>1</load-on-startup>
   </servlet>

   <servlet-mapping>
      <servlet-name>HelloWeb</servlet-name>
      <url-pattern>*.jsp</url-pattern>
   </servlet-mapping>

</web-app>
```

`web.xml` 文件将保存在 Web 应用程序的 `WebContent/WEB-INF` 目录中。`HelloWeb` `DispatcherServlet` 初始化后，框架将尝试从位于应用程序的 `WebContent/WEB-INF` 目录中名为 `[servlet-name]-servlet.xml` 的文件加载应用程序上下文。在本例中，我们的文件将为 `HelloWebservlet.xml`。

接下来，`<servlet-mapping>` 标记指示哪些 URL 将由哪个 `DispatcherServlet` 处理。这里所有以 `.jsp` 结尾的 HTTP 请求都将由 `HelloWeb` `DispatcherServlet` 处理。

如果您不想使用默认文件名 `[servlet-name]-servlet.xml` 和默认位置 `WebContent/WEB-INF`，您可以通过在 `web.xml` 文件中添加 servlet 侦听器 `ContextLoaderListener` 来自定义此文件名和位置如下：

```xml
<web-app...>

   <!-------- DispatcherServlet definition goes here----->
   ....
   <context-param>
      <param-name>contextConfigLocation</param-name>
      <param-value>/WEB-INF/HelloWeb-servlet.xml</param-value>
   </context-param>

   <listener>
      <listener-class>
         org.springframework.web.context.ContextLoaderListener
      </listener-class>
   </listener>

</web-app>
```

现在，让我们检查 `HelloWeb-servlet.xml` 文件所需的配置，该文件位于 Web 应用程序的 `WebContent/WEB-INF` 目录中：

```xml
<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:context = "http://www.springframework.org/schema/context"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans     
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd
   http://www.springframework.org/schema/context 
   http://www.springframework.org/schema/context/spring-context-3.0.xsd">

   <context:component-scan base-package = "com.tutorialspoint" />

   <bean class = "org.springframework.web.servlet.view.InternalResourceViewResolver">
      <property name = "prefix" value = "/WEB-INF/jsp/" />
      <property name = "suffix" value = ".jsp" />
   </bean>

</beans>
```

以下是有关 `HelloWeb-servlet.xml` 文件的要点：

*   `[servlet-name]-servlet.xml` 文件将用于创建定义的 bean，覆盖全局范围内使用相同名称定义的任何 bean 的定义。
*   `<context:component-scan...>` 标签将用于激活 Spring MVC 注释扫描功能，该功能允许使用 `@Controller` 和 `@RequestMapping` 等注释。
*   `InternalResourceViewResolver` 将定义用于解析视图名称的规则。根据上面定义的规则，名为 `hello` 的逻辑视图被委托给位于 `/WEB-INF/jsp/hello.jsp` 的视图实现。

以下部分将向您展示如何创建实际的组件，即控制器、模型和视图。

## 定义控制器

`DispatcherServlet` 将请求委托给控制器以执行特定于它的功能。`@Controller` 注释指示特定类充当控制器的角色。`@RequestMapping` 注释用于将 URL 映射到整个类或特定的处理程序方法。

```java
@Controller
@RequestMapping("/hello")
public class HelloController { 
   @RequestMapping(method = RequestMethod.GET)
   public String printHello(ModelMap model) {
      model.addAttribute("message", "Hello Spring MVC Framework!");
      return "hello";
   }
}
```

`@Controller` 注释将该类定义为 Spring MVC 控制器。这里，`@RequestMapping` 的第一次使用表明该控制器上的所有处理方法都相对于 `/hello` 路径。接下来的注释 `@RequestMapping(method = RequestMethod.GET)` 用于声明 `printHello()` 方法作为控制器的默认服务方法来处理 HTTP GET 请求。您可以定义另一个方法来处理同一 URL 上的任何 POST 请求。

您可以以另一种形式编写上述控制器，您可以在 `@RequestMapping` 中添加其他属性，如下所示：

```java
@Controller
public class HelloController {
   @RequestMapping(value = "/hello", method = RequestMethod.GET)
   public String printHello(ModelMap model) {
      model.addAttribute("message", "Hello Spring MVC Framework!");
      return "hello";
   }
}
```

`value` 属性指示处理程序方法映射到的 URL，`method` 属性定义处理 HTTP GET 请求的服务方法。关于上面定义的控制器，需要注意以下要点：

*   您将在服务方法内定义所需的业务逻辑。您可以根据需要在该方法中调用另一个方法。
*   根据定义的业务逻辑，您将在此方法中创建一个模型。您可以使用 setter 设置不同的模型属性，视图将访问这些属性以呈现最终结果。此示例创建一个具有属性“message”的模型。
*   定义的服务方法可以返回一个字符串，其中包含用于呈现模型的视图的名称。此示例返回“hello”作为逻辑视图名称。

## 创建 JSP 视图

Spring MVC 支持不同表示技术的多种类型的视图。其中包括 - JSP、HTML、PDF、Excel 工作表、XML、Velocity 模板、XSLT、JSON、Atom 和 RSS feed、JasperReports 等。但最常见的是，我们使用用 JSTL 编写的 JSP 模板。

让我们在 `/WEB-INF/hello/hello.jsp` 中编写一个简单的 `hello` 视图：

```jsp
<html>
   <head>
      <title>Hello Spring MVC</title>
   </head>

   <body>
      <h2>${message}</h2>
   </body>
</html>
```

这里 `${message}` 是我们在 Controller 中设置的属性。您可以在视图中显示多个属性。

## Spring Web MVC 框架示例

基于上述概念，让我们检查一些重要的示例，它们将帮助您构建 Spring Web 应用程序：

| 先生。 | 示例和描述 |
| --- | --- |
| 1 | [Spring MVC Hello World 示例](/spring/spring_mvc_hello_world_example.htm) 本示例将解释如何编写一个简单的 Spring Web Hello World 应用程序。 |
| 2 | [Spring MVC 表单处理示例](/spring/spring_mvc_form_handling_example.htm) 本示例将说明如何使用 HTML 表单编写 Spring Web 应用程序，将数据提交到控制器并显示处理结果。 |
| 3 | [Spring页面重定向示例](/spring/spring_page_redirection_example.htm) 了解如何在 Spring MVC 框架中使用页面重定向功能。 |
| 4 | [Spring静态页面示例](/spring/spring_static_pages_example.htm) 了解如何在 Spring MVC 框架中访问静态页面和动态页面。 |
| 5 | [Spring异常处理示例](/spring/spring_exception_handling_example.htm) 了解如何在 Spring MVC 框架中处理异常。 |