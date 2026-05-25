# Spring DI - 内部 Bean Setter

* * *

正如您所知，Java 内部类是在其他类的范围内定义的，类似地，**内部 bean**是在另一个 bean 的范围内定义的 bean。因此，<property/> 或 <constructor-arg/> 元素内的 <bean/> 元素称为内部 bean，如下所示。

```
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">
   <bean id = "outerBean" class = "...">
      <property name = "target">
         <bean id = "innerBean" class = "..."/>
      </property>
   </bean>
</beans>

```

## 例子

以下示例显示了只能使用纯基于 setter 的注入进行依赖项注入的*TextEditor类。*

[让我们更新一下Spring DI - 创建项目](/spring_dependency_injection/spring_dependency_injection_create_project.htm)章节中创建的项目。我们正在添加以下文件 -

*   **TextEditor.java** - 包含 SpellChecker 作为依赖项的类。

*   **SpellChecker.java** - 依赖类。

*   **MainApp.java** - 要运行和测试的主应用程序。

**这是TextEditor.java**文件的内容-

```
package com.tutorialspoint;

public class TextEditor {
   private SpellChecker spellChecker;

   // a setter method to inject the dependency.
   public void setSpellChecker(SpellChecker spellChecker) {
      System.out.println("Inside setSpellChecker." );
      this.spellChecker = spellChecker;
   }
   // a getter method to return spellChecker
   public SpellChecker getSpellChecker() {
      return spellChecker;
   }
   public void spellCheck() {
      spellChecker.checkSpelling();
   }
}

```

**以下是另一个依赖类文件SpellChecker.java**的内容-

```
package com.tutorialspoint;

public class SpellChecker {
   public SpellChecker(){
      System.out.println("Inside SpellChecker constructor." );
   }
   public void checkSpelling(){
      System.out.println("Inside checkSpelling." );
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
      ApplicationContext context = new ClassPathXmlApplicationContext("applicationcontext.xml");
      TextEditor te = (TextEditor) context.getBean("textEditor");
      te.spellCheck();
   }
}

```

以下是配置文件**applicationcontext.xml**，它具有基于 setter 的注入的配置，但使用**内部 bean** -

```
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <!-- Definition for textEditor bean using inner bean -->
   <bean id = "textEditor" class = "com.tutorialspoint.TextEditor">
      <property name = "spellChecker">
         <bean id = "spellChecker" class = "com.tutorialspoint.SpellChecker"/>
      </property>
   </bean>
</beans>

```

## 输出

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息 -

```
Inside SpellChecker constructor.
Inside setSpellChecker.
Inside checkSpelling.

```