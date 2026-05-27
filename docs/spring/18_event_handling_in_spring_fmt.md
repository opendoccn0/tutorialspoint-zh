# Spring 中的事件处理

您在所有章节中都看到，Spring 的核心是 `ApplicationContext`，它管理 bean 的完整生命周期。当加载 bean 时，`ApplicationContext` 会发布某些类型的事件。例如，当上下文启动时发布 `ContextStartedEvent`，当上下文停止时发布 `ContextStoppedEvent`。

`ApplicationContext` 中的事件处理是通过 `ApplicationEvent` 类和 `ApplicationListener` 接口提供的。因此，如果一个 bean 实现了 `ApplicationListener`，那么每次将 `ApplicationEvent` 发布到 `ApplicationContext` 时，都会通知该 bean。

Spring 提供以下标准事件：

| 序号 | Spring 内置事件和描述 |
| :--- | :--- |
| 1 | **上下文刷新事件**：当 `ApplicationContext` 初始化或刷新时，会发布此事件。也可以使用 `ConfigurableApplicationContext` 接口上的 `refresh()` 方法引发此问题。 |
| 2 | **上下文启动事件**：当使用 `ConfigurableApplicationContext` 接口上的 `start()` 方法启动 `ApplicationContext` 时，会发布此事件。您可以轮询数据库，也可以在收到此事件后重新启动任何已停止的应用程序。 |
| 3 | **上下文停止事件**：当使用 `ConfigurableApplicationContext` 接口上的 `stop()` 方法停止 `ApplicationContext` 时，会发布此事件。您可以在收到此事件后进行所需的家务工作。 |
| 4 | **上下文关闭事件**：当使用 `ConfigurableApplicationContext` 接口上的 `close()` 方法关闭 `ApplicationContext` 时，会发布此事件。封闭环境已达到其生命的终点；它无法刷新或重新启动。 |
| 5 | **请求处理事件**：这是一个特定于 Web 的事件，告诉所有 Bean 已处理 HTTP 请求。 |

Spring 的事件处理是单线程的，因此如果发布了一个事件，除非所有接收者都收到消息，否则进程将被阻塞并且流程将不会继续。因此，如果要使用事件处理，则在设计应用程序时应小心。

## 监听上下文事件

要监听上下文事件，bean 应该实现 `ApplicationListener` 接口，该接口只有一个方法 `onApplicationEvent()`。因此，让我们编写一个示例来了解事件如何传播以及如何让代码根据某些事件执行所需的任务。

让我们准备好一个可用的 Eclipse IDE，并按照以下步骤创建一个 Spring 应用程序：

| 步骤 | 描述 |
| :--- | :--- |
| 1 | 创建一个名为 `SpringExample` 的项目，并在创建的项目中的 `src` 文件夹下创建一个包 `com.tutorialspoint`。 |
| 2 | 使用“添加外部 JAR”选项添加所需的 Spring 库，如 *Spring Hello World 示例* 一章中所述。 |
| 3 | 在 `com.tutorialspoint` 包下创建 Java 类 `HelloWorld`、`CStartEventHandler`、`CStopEventHandler` 和 `MainApp`。 |
| 4 | 在 `src` 文件夹下创建 Beans 配置文件 `Beans.xml`。 |
| 5 | 最后一步是创建所有 Java 文件和 Bean 配置文件的内容并运行应用程序，如下所述。 |

以下是 `HelloWorld.java` 文件的内容：

```java
package com.tutorialspoint;

public class HelloWorld {
   private String message;

   public void setMessage(String message){
      this.message  = message;
   }
   public void getMessage(){
      System.out.println("Your Message : " + message);
   }
}
```

以下是 `CStartEventHandler.java` 文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ApplicationListener;
import org.springframework.context.event.ContextStartedEvent;

public class CStartEventHandler 
   implements ApplicationListener<ContextStartedEvent>{

   public void onApplicationEvent(ContextStartedEvent event) {
      System.out.println("ContextStartedEvent Received");
   }
}
```

以下是 `CStopEventHandler.java` 文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ApplicationListener;
import org.springframework.context.event.ContextStoppedEvent;

public class CStopEventHandler 
   implements ApplicationListener<ContextStoppedEvent>{

   public void onApplicationEvent(ContextStoppedEvent event) {
      System.out.println("ContextStoppedEvent Received");
   }
}
```

以下是 `MainApp.java` 文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ConfigurableApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ConfigurableApplicationContext context = 
         new ClassPathXmlApplicationContext("Beans.xml");

      // Let us raise a start event.
      context.start();

      HelloWorld obj = (HelloWorld) context.getBean("helloWorld");
      obj.getMessage();

      // Let us raise a stop event.
      context.stop();
   }
}
```

以下是配置文件 `Beans.xml`：

```xml
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <bean id = "helloWorld" class = "com.tutorialspoint.HelloWorld">
      <property name = "message" value = "Hello World!"/>
   </bean>

   <bean id = "cStartEventHandler" class = "com.tutorialspoint.CStartEventHandler"/>
   <bean id = "cStopEventHandler" class = "com.tutorialspoint.CStopEventHandler"/>

</beans>
```

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息：

```
ContextStartedEvent Received
Your Message : Hello World!
ContextStoppedEvent Received
```

如果您愿意，您可以发布自己的自定义事件，稍后您可以捕获相同的事件以对这些自定义事件采取任何操作。如果您有兴趣编写自己的自定义事件，可以查看 [Spring 中的自定义事件](/spring/custom_events_in_spring.htm)。