# Spring DI - 基于 Setter

* * *

基于 Setter 的 DI 是通过容器在调用无参构造函数或无参静态工厂方法来实例化您的 bean 后调用您的 bean 上的 setter 方法来完成的。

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

这里您需要检查 setter 方法的命名约定。为了设置变量**pellChecker，**我们使用**setSpellChecker()**方法，该方法与Java POJO类非常相似。**让我们创建另一个依赖类文件SpellChecker.java**的内容-

```
package com.tutorialspoint;

public class SpellChecker {
   public SpellChecker(){
      System.out.println("Inside SpellChecker constructor." );
   }
   public void checkSpelling() {
      System.out.println("Inside checkSpelling." );
   }
}

```

**以下是MainApp.java**文件的内容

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

以下是配置文件**applicationcontext.xml**，其中包含基于 setter 的注入的配置 -

```
<?xml version = "1.0" encoding = "UTF-8"?>

<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd">

   <!-- Definition for textEditor bean -->
   <bean id = "textEditor" class = "com.tutorialspoint.TextEditor">
      <property name = "spellChecker" ref = "spellChecker"/>
   </bean>

   <!-- Definition for spellChecker bean -->
   <bean id = "spellChecker" class = "com.tutorialspoint.SpellChecker"></bean>
</beans>

```

您应该注意基于构造函数的注入和基于 setter 的注入中定义的 applicationcontext.xml 文件的差异。唯一的区别是在 <bean> 元素内部，我们使用 <constructor-arg> 标签进行基于构造函数的注入，使用 <property> 标签进行基于 setter 的注入。

第二个需要注意的要点是，如果您要传递对对象的引用，则需要使用<property> 标记的**ref**属性，如果您直接传递**值**，则应该使用 value 属性。

## 输出

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，这将打印以下消息 -

```
Inside SpellChecker constructor.
Inside setSpellChecker.
Inside checkSpelling.

```