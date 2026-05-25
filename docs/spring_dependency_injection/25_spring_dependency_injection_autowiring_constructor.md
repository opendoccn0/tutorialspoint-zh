# Spring DI - 自动装配构造函数

* * *

*此模式与byType*非常相似，但它适用于构造函数参数。Spring 容器查看在 XML 配置文件中设置了*自动装配属性的**构造函数的 bean。*然后，它尝试将其构造函数的参数与配置文件中的 bean 名称之一进行匹配和连接。如果找到匹配项，它将注入这些 bean。否则，bean 将不会被连接。

例如，如果一个 bean 定义通过配置文件中的*构造函数设置为自动装配，并且它有一个带有**SpellChecker*类型参数之一的构造函数，则 Spring 会查找名为*SpellChecker*的 bean 定义，并使用它来设置构造函数的参数。您仍然可以使用 <constructor-arg> 标签连接剩余的参数。下面的例子将说明这个概念。

## 例子

以下示例显示了只能使用构造函数进行依赖项注入的*TextEditor类。*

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

   public TextEditor(SpellChecker spellChecker, String name) {
      this.spellChecker = spellChecker;
      this.name = name;
   }
   public SpellChecker getSpellChecker() {
      return spellChecker;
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
   <bean id = "textEditor" class = "com.tutorialspoint.TextEditor" autowire = "constructor">
      <constructor-arg name = "name" value = "Generic Text Editor" />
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