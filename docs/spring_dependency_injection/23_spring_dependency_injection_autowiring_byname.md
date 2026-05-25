# Spring DI - 自动装配 ByName

* * *

此模式指定按属性名称自动装配。Spring 容器查看XML 配置文件中*自动装配*属性设置为*byName的 bean。*然后，它尝试将其属性与配置文件中同名定义的 bean 进行匹配和连接。如果找到匹配项，它将注入这些 bean。否则，bean 将不会被连接。

例如，如果一个bean定义在配置文件中设置为autowire *byName ，并且它包含一个**spellChecker*属性（即它有一个*setSpellChecker* (...)方法），Spring会查找一个名为spellChecker的bean定义，并使用它来设置属性。您仍然可以使用 <property> 标签连接其余属性。下面的例子将说明这个概念。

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

以下是配置文件**applicationcontext.xml ，其中包含****按名称**自动装配的配置-

```
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <!-- Definition for textEditor bean -->
   <bean id = "textEditor" class = "com.tutorialspoint.TextEditor" autowire = "byName">
      <property name = "name" value = "Generic Text Editor" />
   </bean>

   <!-- Definition for spellChecker bean -->
   <bean id = "spellChecker" class = "com.tutorialspoint.SpellChecker"></bean>
</beans>

```

## 输出

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息 -

```
Inside SpellChecker constructor.
Inside checkSpelling.

```