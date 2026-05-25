# Spring SpEL - 基于注释的配置

* * *

SpEL 表达式可用于基于注释的 bean 配置

## 句法

以下是在基于注释的配置中使用表达式的示例。

```
@Value("#{ T(java.lang.Math).random() * 100.0 }")
private int id;

```

在这里，我们使用 @Value 注释，并且在属性上指定了 SpEL 表达式。类似地，我们也可以在 setter 方法、构造函数和自动装配期间指定 SpEL 表达式。

```
@Value("#{ systemProperties['user.country'] }")
public void setCountry(String country) {
   this.country = country;
}

```

以下示例显示了各种用例。

## 例子

[让我们更新在Spring SpEL - 创建项目](/spring_expression_language/spring_expression_language_create_project.htm)章节中创建的项目。我们正在添加/更新以下文件 -

*   **Employee.java** - 员工类。

*   **AppConfig.java** - 配置类。

*   **MainApp.java** - 要运行和测试的主应用程序。

**这是Employee.java**文件的内容-

```
package com.tutorialspoint;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

@Component
public class Employee {
   @Value("#{ T(java.lang.Math).random() * 100.0 }")
   private int id;
   private String name;	
   private String country;

   public int getId() {
      return id;
   }
   public void setId(int id) {
      this.id = id;
   }
   public String getName() {
      return name;
   }
   @Value("Mahesh")
   public void setName(String name) {
      this.name = name;
   }
   public String getCountry() {
      return country;
   }
   @Value("#{ systemProperties['user.country'] }")
   public void setCountry(String country) {
      this.country = country;
   }
   @Override
   public String toString() {
      return "[" + id + ", " + name + ", " + country + "]";
   }
}

```

**这是AppConfig.java**文件的内容-

```
package com.tutorialspoint;

import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;

@Configuration
@ComponentScan(basePackages = "com.tutorialspoint")
public class AppConfig {
}

```

**这是MainApp.java**文件的内容-

```
package com.tutorialspoint;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      AnnotationConfigApplicationContext context = new AnnotationConfigApplicationContext();
      context.register(AppConfig.class);
      context.refresh();

      Employee emp = context.getBean(Employee.class);
      System.out.println(emp);	   
   }
}

```

## 输出

```
[84, Mahesh, IN]

```