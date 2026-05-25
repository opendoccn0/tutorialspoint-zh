# Spring-Bean定义继承

* * *

一个bean定义可以包含很多配置信息，包括构造函数参数、属性值和容器特定的信息，例如初始化方法、静态工厂方法名称等。

子 bean 定义从父定义继承配置数据。子定义可以根据需要覆盖某些值或添加其他值。

Spring Bean定义继承与Java类继承无关，但继承概念是相同的。您可以将父 bean 定义定义为模板，其他子 bean 可以从父 bean 继承所需的配置。

**当您使用基于 XML 的配置元数据时，您可以使用父**属性来指示子 bean 定义，并将父 bean 指定为该属性的值。

## 例子

让我们准备好一个可用的 Eclipse IDE，并按照以下步骤创建一个 Spring 应用程序 -

| 脚步 | 描述 |
| 1 | 创建一个名为*SpringExample*的项目，并在创建的项目中的**src**文件夹下创建一个包*com.tutorialspoint 。* |
| 2 | *使用“添加外部 JAR”*选项添加所需的 Spring 库，如*Spring Hello World 示例一*章中所述。 |
| 3 | 在*com.tutorialspoint*包下创建 Java 类*HelloWorld*、*HelloIndia*和*MainApp*。 |
| 4 | 在**src**文件夹下创建Beans配置文件*Beans.xml*。 |
| 5 | 最后一步是创建所有 Java 文件和 Bean 配置文件的内容并运行应用程序，如下所述。 |

以下是配置文件**Beans.xml**，其中我们定义了“helloWorld”bean，它具有两个属性*message1*和*message2*。接下来，“helloIndia”bean 已通过使用**parent**属性定义为“helloWorld”bean 的子级。子 bean按原样继承*message2属性，并覆盖**message1*属性并引入另一个属性*message3*。

```
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <bean id = "helloWorld" class = "com.tutorialspoint.HelloWorld">
      <property name = "message1" value = "Hello World!"/>
      <property name = "message2" value = "Hello Second World!"/>
   </bean>

   <bean id ="helloIndia" class = "com.tutorialspoint.HelloIndia" parent = "helloWorld">
      <property name = "message1" value = "Hello India!"/>
      <property name = "message3" value = "Namaste India!"/>
   </bean>
</beans>

```

**这是HelloWorld.java**文件的内容-

```
package com.tutorialspoint;

public class HelloWorld {
   private String message1;
   private String message2;

   public void setMessage1(String message){
      this.message1 = message;
   }
   public void setMessage2(String message){
      this.message2 = message;
   }
   public void getMessage1(){
      System.out.println("World Message1 : " + message1);
   }
   public void getMessage2(){
      System.out.println("World Message2 : " + message2);
   }
}

```

**这是HelloIndia.java**文件的内容-

```
package com.tutorialspoint;

public class HelloIndia {
   private String message1;
   private String message2;
   private String message3;

   public void setMessage1(String message){
      this.message1 = message;
   }
   public void setMessage2(String message){
      this.message2 = message;
   }
   public void setMessage3(String message){
      this.message3 = message;
   }
   public void getMessage1(){
      System.out.println("India Message1 : " + message1);
   }
   public void getMessage2(){
      System.out.println("India Message2 : " + message2);
   }
   public void getMessage3(){
      System.out.println("India Message3 : " + message3);
   }
}

```

**以下是MainApp.java**文件的内容-

```
package com.tutorialspoint;

import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ApplicationContext context = new ClassPathXmlApplicationContext("Beans.xml");

      HelloWorld objA = (HelloWorld) context.getBean("helloWorld");
      objA.getMessage1();
      objA.getMessage2();

      HelloIndia objB = (HelloIndia) context.getBean("helloIndia");
      objB.getMessage1();
      objB.getMessage2();
      objB.getMessage3();
   }
}

```

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息 -

```
World Message1 : Hello World!
World Message2 : Hello Second World!
India Message1 : Hello India!
India Message2 : Hello Second World!
India Message3 : Namaste India!

```

如果您在这里观察到，我们在创建“helloIndia”bean 时没有传递 message2，但由于 Bean 定义继承，它被传递了。

## Bean 定义模板

您可以创建一个 Bean 定义模板，其他子 Bean 定义可以使用该模板，而无需花费太多精力。在定义 Bean 定义模板时，不应指定**类**属性，而应指定**抽象** 属性，并且应指定值为**true**的抽象属性，如以下代码片段所示 -

```
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <bean id = "beanTeamplate" abstract = "true">
      <property name = "message1" value = "Hello World!"/>
      <property name = "message2" value = "Hello Second World!"/>
      <property name = "message3" value = "Namaste India!"/>
   </bean>

   <bean id = "helloIndia" class = "com.tutorialspoint.HelloIndia" parent = "beanTeamplate">
      <property name = "message1" value = "Hello India!"/>
      <property name = "message3" value = "Namaste India!"/>
   </bean>

</beans>

```

父 bean 无法自行实例化，因为它不完整，并且它也被显式标记为*Abstract*。当定义像这样抽象时，它只能用作纯模板 bean 定义，充当子定义的父定义。