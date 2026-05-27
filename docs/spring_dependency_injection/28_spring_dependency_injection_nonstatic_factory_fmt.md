# Spring DI - 非静态工厂

Spring 提供了一个选项，可以在非静态工厂方法的情况下使用工厂方法和工厂 bean 属性来注入依赖项。

## 例子

以下示例显示了只能使用纯基于 setter 的注入进行依赖项注入的`TextEditor`类。

[让我们更新一下Spring DI - 创建项目](/spring_dependency_injection/spring_dependency_injection_create_project.htm)章节中创建的项目。我们正在添加以下文件 -

*   `TextEditor.java` - 包含 `SpellChecker` 作为依赖项的类。
*   `SpellChecker.java` - 依赖类。
*   `MainApp.java` - 要运行和测试的主应用程序。

这是`TextEditor.java`文件的内容：

```java
package com.tutorialspoint;

public class TextEditor {
   private SpellChecker spellChecker;
   private String name;

   public void setSpellChecker( SpellChecker spellChecker ){
      this.spellChecker = spellChecker;
   }
   public SpellChecker getSpellChecker() {
      return spellChecker;
   }
   public void setName(String name) {
      this.name = name;
   }
   public String getName() {
      return name;
   }
   public void spellCheck() {
      spellChecker.checkSpelling();
   }
}
```

以下是另一个依赖类文件`SpellChecker.java`的内容：

这个类的构造函数是私有的。所以它的对象不能被其他对象直接使用 `new` 操作符创建。它有一个非静态工厂方法来获取实例。

```java
package com.tutorialspoint;

public class SpellChecker {
   private SpellChecker(){
      System.out.println("Inside SpellChecker constructor." );
   }
   public SpellChecker getInstance() {
      System.out.println("Inside SpellChecker getInstance." );
      return new SpellChecker();
   }
   public void checkSpelling(){
      System.out.println("Inside checkSpelling." );
   }
}
```

以下是`MainApp.java`文件的内容：

```java
package com.tutorialspoint;

import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ApplicationContext context = new ClassPathXmlApplicationContext("applicationcontext.xml");
      TextEditor te = (TextEditor) context.getBean("textEditor");
      te.spellCheck();
   }
}
```

以下是配置文件`applicationcontext.xml`，其中包含按名称自动装配的配置：

```xml
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <!-- Definition for textEditor bean -->
   <bean id = "textEditor" class = "com.tutorialspoint.TextEditor" autowire = "byName">
      <property name = "name" value = "Generic Text Editor" />
   </bean>

   <bean id = "spellCheckFactory" class = "com.tutorialspoint.SpellChecker"></bean>

   <!-- Definition for spellChecker bean -->
   <bean id = "spellChecker" class = "com.tutorialspoint.SpellChecker" factory-method="getInstance">
      <factory-bean value="spellCheckFactory"/>
   </bean>

</beans>
```

## 输出

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息：

```
Inside SpellChecker constructor.
Inside SpellChecker getInstance.
Inside SpellChecker constructor.
Inside checkSpelling.
```