# Spring AOP - 基于 XML 的切入点

## 加入点

`JoinPoint` 代表应用程序中可以插入 AOP 方面的点。您也可以说，它是应用程序中使用 Spring AOP 框架执行操作的实际位置。考虑以下示例 -
*   包中包含的所有方法类。
*   类的特定方法。

## 切入点

`PointCut` 是一组一个或多个应在其中执行建议的连接点。您可以使用表达式或模式指定切点，正如我们将在 AOP 示例中看到的那样。在 Spring 中，`PointCut` 有助于使用特定的 `JoinPoints` 来应用建议。考虑以下示例 -
*   表达式 =“执行(* com.tutorialspoint.*.*(..))”
*   表达式 = "执行(* com.tutorialspoint.Student.getName(..))"

## 句法

```
<aop:config>
   <aop:aspect id = "log" ref = "adviceClass">
      <aop:pointcut id = "PointCut-id" expression = "execution( expression )"/>    
   </aop:aspect>
</aop:config>
```
在哪里，
*   `adviceClass` - 包含建议方法的类的引用
*   `PointCut-id` - 切点的 id
*   `execution( expression )` - 涵盖要应用建议的方法的表达式。

为了理解上述与 `JoinPoint` 和 `PointCut` 相关的概念，让我们编写一个示例来实现一些 `PointCut`。为了编写我们的示例并提供一些建议，让我们有一个可用的 Eclipse IDE，并使用以下步骤创建一个 Spring 应用程序。

| 步 | 描述 |
| 1 | [更新在Spring AOP - 应用程序](/springaop/springaop_application.htm)一章下创建的项目*Student*。 |
| 2 | 更新 bean 配置并运行应用程序，如下所述。 |

**以下是`Logging.java`**文件的内容。这实际上是方面模块的示例，它定义了在各个点调用的方法。

```
package com.tutorialspoint;

public class Logging { 
   /** 
      * This is the method which I would like to execute
      * before a selected method execution.
   */
   public void beforeAdvice(){
      System.out.println("Going to setup student profile.");
   }   
}
```

**以下是`Student.java`**文件的内容。

```
package com.tutorialspoint;

public class Student {
   private Integer age;
   private String name;

   public void setAge(Integer age) {
      this.age = age;
   }
   public Integer getAge() {
      System.out.println("Age : " + age );
      return age;
   }
   public void setName(String name) {
      this.name = name;
   }
   public String getName() {
      System.out.println("Name : " + name );
      return name;
   }
   public void printThrowException(){
      System.out.println("Exception raised");
      throw new IllegalArgumentException();
   }
}
```

**以下是`MainApp.java`**文件的内容。

```
package com.tutorialspoint;

import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ApplicationContext context = new ClassPathXmlApplicationContext("Beans.xml");

      Student student = (Student) context.getBean("student");
      student.getName();
      student.getAge();     
   }
}
```

以下是配置文件**`Beans.xml`**。

```
<?xml version = "1.0" encoding = "UTF-8"?>
<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance" 
   xmlns:aop = "http://www.springframework.org/schema/aop"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd 
   http://www.springframework.org/schema/aop 
   http://www.springframework.org/schema/aop/spring-aop-3.0.xsd ">

   <aop:config>
      <aop:aspect id = "log" ref = "logging">
         <aop:pointcut id = "selectAll" 
         expression = "execution(* com.tutorialspoint.*.*(..))"/>
         <aop:before pointcut-ref = "selectAll" method = "beforeAdvice"/>         
      </aop:aspect>
   </aop:config>

   <!-- Definition for student bean -->
   <bean id = "student" class = "com.tutorialspoint.Student">
      <property name = "name"  value = "Zara" />
      <property name = "age"  value = "11"/>      
   </bean>

   <!-- Definition for logging aspect -->
   <bean id = "logging" class = "com.tutorialspoint.Logging"/> 

</beans>
```

创建完源文件和 bean 配置文件后，运行该应用程序。如果您的应用程序一切正常，它将打印以下消息。

```
Going to setup student profile.
Name : Zara
Going to setup student profile.
Age : 11
```

上面定义的 `<aop:pointcut>` 选择了 `com.tutorialspoint` 包下定义的所有方法。让我们假设，您想要在特定方法之前或之后执行您的建议，您可以通过用实际的类和方法名称替换 `PointCut` 定义中的星号 (`*`) 来定义 `PointCut` 以缩小执行范围。下面是一个修改后的 XML 配置文件来展示这个概念。

```
<?xml version = "1.0" encoding = "UTF-8"?>
<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance" 
   xmlns:aop = "http://www.springframework.org/schema/aop"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd 
   http://www.springframework.org/schema/aop 
   http://www.springframework.org/schema/aop/spring-aop-3.0.xsd ">

   <aop:config>
      <aop:aspect id = "log" ref = "logging">
         <aop:pointcut id = "selectAll" 
         expression = "execution(* com.tutorialspoint.Student.getName(..))"/>
         <aop:before pointcut-ref = "selectAll" method = "beforeAdvice"/>         
      </aop:aspect>
   </aop:config>

   <!-- Definition for student bean -->
   <bean id = "student" class = "com.tutorialspoint.Student">
      <property name = "name"  value = "Zara" />
      <property name = "age"  value = "11"/>      
   </bean>

   <!-- Definition for logging aspect -->
   <bean id = "logging" class = "com.tutorialspoint.Logging"/> 

</beans>
```

## 运行项目

创建完源文件和配置文件后，运行您的应用程序。右键单击应用程序中的 `MainApp.java` 并使用 `run as Java Application` 命令。如果您的应用程序一切正常，它将打印以下消息。

```
Going to setup student profile.
Name : Zara
Age : 11 
```