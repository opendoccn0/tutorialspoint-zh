# 春季定制活动

编写和发布您自己的自定义事件需要执行许多步骤。按照本章给出的说明编写、发布和处理自定义 Spring 事件。

## 步骤

| 步骤 | 描述 |
| :--- | :--- |
| 1 | 创建一个名为`SpringExample`的项目，并在创建的项目中的`src`文件夹下创建一个包`com.tutorialspoint`。所有的类都将在这个包下创建。 |
| 2 | 使用“添加外部 JAR”选项添加所需的 Spring 库，如*Spring Hello World 示例一*章中所述。 |
| 3 | 通过扩展`ApplicationEvent`创建事件类`CustomEvent`。该类必须定义一个默认构造函数，该构造函数应从`ApplicationEvent`类继承构造函数。 |
| 4 | 定义事件类后，您可以从任何类发布它，例如实现`ApplicationEventPublisherAware`的`CustomEventPublisher`。您还需要在 XML 配置文件中将此类声明为 bean，以便容器可以将该 bean 识别为事件发布者，因为它实现了`ApplicationEventPublisherAware`接口。 |
| 5 | 发布的事件可以在类中处理，例如`CustomEventHandler`，它实现`ApplicationListener`接口并为自定义事件实现`onApplicationEvent`方法。 |
| 6 | 在`src`文件夹下创建 beans 配置文件`Beans.xml`和一个将用作 Spring 应用程序的`MainApp`类。 |
| 7 | 最后一步是创建所有 Java 文件和 Bean 配置文件的内容并运行应用程序，如下所述。 |

## 代码实现

以下是`CustomEvent.java`文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ApplicationEvent;

public class CustomEvent extends ApplicationEvent{
   public CustomEvent(Object source) {
      super(source);
   }
   public String toString(){
      return "My Custom Event";
   }
}
```

以下是`CustomEventPublisher.java`文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ApplicationEventPublisher;
import org.springframework.context.ApplicationEventPublisherAware;

public class CustomEventPublisher implements ApplicationEventPublisherAware {
   private ApplicationEventPublisher publisher;

   public void setApplicationEventPublisher(ApplicationEventPublisher publisher) {
      this.publisher = publisher;
   }
   public void publish() {
      CustomEvent ce = new CustomEvent(this);
      publisher.publishEvent(ce);
   }
}
```

以下是`CustomEventHandler.java`文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ApplicationListener;

public class CustomEventHandler implements ApplicationListener<CustomEvent> {
   public void onApplicationEvent(CustomEvent event) {
      System.out.println(event.toString());
   }
}
```

以下是`MainApp.java`文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ConfigurableApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ConfigurableApplicationContext context =
         new ClassPathXmlApplicationContext("Beans.xml");

      CustomEventPublisher cvp =
         (CustomEventPublisher) context.getBean("customEventPublisher");

      cvp.publish();
      cvp.publish();
   }
}
```

## 配置

以下是配置文件`Beans.xml`：

```xml
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <bean id = "customEventHandler" class = "com.tutorialspoint.CustomEventHandler"/>
   <bean id = "customEventPublisher" class = "com.tutorialspoint.CustomEventPublisher"/>

</beans>
```

## 运行结果

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息：

```
My Custom Event
My Custom Event
```