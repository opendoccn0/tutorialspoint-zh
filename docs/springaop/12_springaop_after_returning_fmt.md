# Spring AOP - 基于 XML 返回建议后

**After**是一种通知类型，确保仅当方法成功完成时通知才会在方法执行后运行。以下是 after 建议的语法。

## 句法

```xml
<aop:config>
   <aop:aspect id = "log" ref = "logging">
      <aop:pointcut id = "PointCut-id" expression = "execution( expression )"/>    
      <aop:after-returning pointcut-ref = "PointCut-id" 
         returning = "retVal" method = "methodName"/>
   </aop:aspect>
</aop:config>
```

在哪里，

*   `PointCut-id` - 切点的 id。
*   `methodName` - 被调用函数成功返回后要调用的函数的方法名称。

为了理解上述与 After Returning Advice 相关的概念，让我们编写一个示例来实现 After Returning Advice。为了编写我们的示例并提供一些建议，让我们有一个可用的 Eclipse IDE，并使用以下步骤创建一个 Spring 应用程序 -

| 步 | 描述 |
| :--- | :--- |
| 1 | [更新在Spring AOP - 应用程序](/springaop/springaop_application.htm)一章下创建的项目`Student`。 |
| 2 | 更新 bean 配置并运行应用程序，如下所述。 |

以下是`Logging.java`文件的内容。这实际上是方面模块的示例，它定义了在各个点调用的方法。

```java
package com.tutorialspoint;

public class Logging {
   /** 
      * This is the method which I would like to execute
      * when any method returns.
   */
   public void afterReturningAdvice(Object retVal){
      System.out.println("Returning:" + retVal.toString() );
   }
}
```

以下是`Student.java`文件的内容。

```java
package com.tutorialspoint;

public class Student {
   private Integer age;
   private String name;
   public void setAge(Integer age) {
      this.age = age;
   }
   public Integer getAge() {
      System.out.println("Age : " + age );
      System.out.println("Exception raised");
      throw new IllegalArgumentException();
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

以下是`MainApp.java`文件的内容。

```java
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

以下是配置文件`Beans.xml`。

```xml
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
         <aop:after-returning pointcut-ref = "selectAll" 
            method = "afterReturningAdvice" returning = "retVal"/>         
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

创建完源文件和配置文件后，运行您的应用程序。右键单击应用程序中的`MainApp.java`并使用 `run as Java Application` 命令。如果您的应用程序一切正常，它将打印以下消息。

```
Name : Zara
Returning : Name
Age : 11
Exception raised
```