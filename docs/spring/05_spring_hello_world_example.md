# Spring - Hello World 示例

* * *

让我们开始使用 Spring 框架进行实际编程。[在开始使用 Spring 框架编写第一个示例之前，您必须确保已按照Spring - 环境设置](/spring/spring_environment_setup.htm)一章中的说明正确设置 Spring 环境。我们还假设您有一些关于 Eclipse IDE 的工作知识。

现在让我们继续编写一个简单的 Spring 应用程序，它将打印“Hello World!” 或基于 Spring Beans 配置文件中完成的配置的任何其他消息。

## 第 1 步 - 创建 Java 项目

第一步是使用 Eclipse IDE 创建一个简单的 Java 项目。按照选项“**文件”→“新建”→“项目”**，最后从向导列表中选择**“Java 项目向导”。**现在使用向导窗口将您的项目命名为**HelloSpring，如下所示 -**

![你好春天向导](img/ffb28548dd83220c219a97139b90359c.png)

成功创建项目后，您的**项目资源管理器**中将包含以下内容-

![你好春天目录](img/d1423a1aac88de0604159f2b60530ca5.png)

## 第 2 步 - 添加所需的库

第二步，让我们在项目中添加 Spring 框架和通用日志记录 API 库。为此，右键单击您的项目名称**HelloSpring** ，然后按照上下文菜单中提供的以下选项进行操作 -**构建路径 → 配置构建路径**以显示 Java 构建路径窗口，如下所示 -

![Java 构建路径](img/895d0597c3c2051fcf94929912148c7e.png)

现在，使用**“库”选项卡下的****“添加外部 JAR”**按钮从 Spring 框架和通用日志记录安装目录添加以下核心 JAR -

 ***   公共日志记录-1.1.1

*   spring-aop-4.1.6.RELEASE

*   spring-aspects-4.1.6.RELEASE

*   spring-beans-4.1.6.RELEASE

*   spring-context-4.1.6.RELEASE

*   spring-context-support-4.1.6.RELEASE

*   spring-core-4.1.6.RELEASE

*   spring-表达式-4.1.6.RELEASE

*   spring-instrument-4.1.6.RELEASE

*   spring-instrument-tomcat-4.1.6.RELEASE

*   spring-jdbc-4.1.6.RELEASE

*   spring-jms-4.1.6.RELEASE

*   spring-messaging-4.1.6.RELEASE

*   spring-orm-4.1.6.RELEASE

*   spring-oxm-4.1.6.RELEASE

*   spring-test-4.1.6.RELEASE

*   spring-tx-4.1.6.RELEASE

*   spring-web-4.1.6.RELEASE

*   spring-webmvc-4.1.6.RELEASE

*   spring-webmvc-portlet-4.1.6.RELEASE

*   spring-websocket-4.1.6.RELEASE

## 第 3 步 - 创建源文件

现在让我们在**HelloSpring**项目下创建实际的源文件。首先我们需要创建一个名为**com.tutorialspoint**的包。为此，请右键单击包资源管理器部分中的**src**并按照选项 - **New → Package**。

接下来我们将在 com.tutorialspoint 包下创建**HelloWorld.java**和**MainApp.java文件。**

![Spring源文件](img/21370f983c5155b10f9f02f1b70e55ad.png)

**这是HelloWorld.java**文件的内容-

```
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

**以下是第二个文件MainApp.java**的内容-

```
package com.tutorialspoint;

import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ApplicationContext context = new ClassPathXmlApplicationContext("Beans.xml");
      HelloWorld obj = (HelloWorld) context.getBean("helloWorld");
      obj.getMessage();
   }
}

```

关于主程序，需要注意以下两个要点 -

*   第一步是创建一个应用程序上下文，我们在其中使用框架 API **ClassPathXmlApplicationContext()**。该API加载bean配置文件，并最终根据提供的API，它负责创建和初始化所有对象，即配置文件中提到的bean。

*   第二步是使用创建的上下文的**getBean()方法获取所需的 bean。**该方法使用bean ID返回一个通用对象，最终可以将其转换为实际对象。一旦你有了一个对象，你就可以使用这个对象来调用任何类方法。

## 第 4 步 - 创建 Bean 配置文件

您需要创建一个 Bean 配置文件，它是一个 XML 文件，充当将 Bean（即类）粘合在一起的粘合剂。该文件需要在**src**目录下创建，如下图所示 -

![Bean 配置文件](img/550d123e6e96870a41efe7ce13221bcb.png)

通常开发人员将此文件命名为**Beans.xml**，但您可以独立选择您喜欢的任何名称。您必须确保该文件在 CLASSPATH 中可用，并在创建应用程序上下文时在主应用程序中使用相同的名称，如 MainApp.java 文件中所示。

Beans.xml 用于为不同的 bean 分配唯一的 ID，并控制具有不同值的对象的创建，而不影响任何 Spring 源文件。例如，使用以下文件，您可以传递“message”变量的任何值，并且可以打印不同的消息值，而不会影响 HelloWorld.java 和 MainApp.java 文件。让我们看看它是如何工作的 -

```
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <bean id = "helloWorld" class = "com.tutorialspoint.HelloWorld">
      <property name = "message" value = "Hello World!"/>
   </bean>

</beans>

```

当Spring应用程序加载到内存中时，框架使用上面的配置文件来创建所有定义的bean，并为它们分配一个在**<bean>**标记中定义的唯一ID。您可以使用**<property>**标签来传递创建对象时使用的不同变量的值。

## 第 5 步 - 运行程序

创建完源文件和 beans 配置文件后，您就可以执行此步骤，即编译和运行程序。为此，请保持 MainApp.Java 文件选项卡处于活动状态，并使用Eclipse IDE 中提供的**“运行”选项或使用****Ctrl + F11**编译并运行**MainApp**应用程序。如果您的应用程序一切正常，这将在 Eclipse IDE 的控制台中打印以下消息 -

```
Your Message : Hello World!

```

恭喜，您已经成功创建了您的第一个 Spring 应用程序。通过更改“message”属性的值并保持两个源文件不变，您可以看到上述 Spring 应用程序的灵活性。**