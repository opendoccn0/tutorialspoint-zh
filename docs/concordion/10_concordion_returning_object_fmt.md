# Concordion - 返回对象

Concordion 执行命令可用于以对象的形式获取Behave的结果，使用对象我们可以获得Behave的多个输出。例如，考虑以下要求：

```
The full name Robert De is to be broken into first name Robert and last name De.
```

这里我们需要一个 `split` 函数，它接受用户名并返回一个以名字和姓氏作为属性的结果对象，以便我们可以使用它们。

如果我们想为这样的 `split` 函数编写一个规范，该函数需要用户名并输出结果对象，那么规范如下：

```
<p>The full name <span concordion:execute = "#result = split(#TEXT)">Robert 
   De</span> is to be broken into first name 
   <span concordion:assertEquals = "#result.firstName">Robert</span> and last name 
   <span concordion:assertEquals = "#result.lastName">De</span>.</p>
```

当Concordion解析文档时，它会将特殊变量 `#TEXT` 的值设置为当前元素的值“Robert De”，并将其传递给 `split` 函数。然后，它将使用 `execute` 命令执行参数为 `#TEXT` 的 `split()` 方法，并将结果设置到 `#result` 变量中，并使用结果对象，打印 `firstName` 和 `lastName` 属性作为输出。

## 例子

让我们有一个可用的 Eclipse IDE，并按照下面给出的步骤创建一个 Concordion 应用程序：

| 步 | 描述 |
| :--- | :--- |
| 1 | 创建一个名为 `concordion` 的项目，并在创建的项目中的 `src` 文件夹下创建一个包 `com.tutorialspoint`。 |
| 2 | 使用“添加外部 JAR”选项添加所需的 Concordion 库，如 `Concordion - 第一个应用程序` 章节中所述。 |
| 3 | 在 `com.tutorialspoint` 包下创建 Java 类 `System`、`Result`。 |
| 4 | 在 `specs.tutorialspoint` 包下创建Fixture类 `SystemFixture`。 |
| 5 | 在 `specs.tutorialspoint` 包下创建规范html `System.html`。 |
| 6 | 最后一步是创建所有 Java 文件和规范文件的内容并运行应用程序，如下所述。 |

这是 `Result.java` 文件的内容：

```
package com.tutorialspoint;
public class Result {
   private String firstName;
   private String lastName;

   public String getFirstName() {
      return firstName;
   }

   public void setFirstName(String firstName) {
      this.firstName = firstName;
   }

   public String getLastName() {
      return lastName;
   }

   public void setLastName(String lastName) {
      this.lastName = lastName;
   } 
}
```

这是 `System.java` 文件的内容：

```
package com.tutorialspoint;
public class System {
   public Result split(String userName){
      Result result = new Result();
      String[] words = userName.split(" ");
      result.setFirstName(words[0]);
      result.setLastName(words[1]);
      return result;
   }
}
```

以下是 `SystemFixture.java` 文件的内容：

```
package specs.tutorialspoint;

import com.tutorialspoint.Result;
import com.tutorialspoint.System;
import org.concordion.integration.junit4.ConcordionRunner;
import org.junit.runner.RunWith;

@RunWith(ConcordionRunner.class)
public class SystemFixture {
   System system = new System();
   public Result split(String userName){
      return system.split(userName);
   }  
}
```

以下是 `System.html` 文件的内容：

```
<html xmlns:concordion = "http://www.concordion.org/2007/concordion">
   <head>
      <link href = "../concordion.css" rel = "stylesheet" type = "text/css" />
   </head>
   <body>
      <h1>System Specifications</h1>
      <p>We are building specifications for our online order tracking application.</p>
      <p>Following is the requirement to split full name of a logged in user to its 
         constituents by splitting name by whitespace:</p>
      <div class = "example">      
         <h3>Example</h3>
         <p>The full name <span concordion:execute = "#result = split(#TEXT)">Robert 
            De</span> is to be broken into first name <span 
            concordion:assertEquals = "#result.firstName">Robert</span> and last name <span 
            concordion:assertEquals = "#result.lastName">De</span>.</p>
      </div>
   </body>
</html>
```

完成源文件和规范文件的创建后，让我们将应用程序作为 JUnit 测试运行。如果您的应用程序一切正常，那么它将产生以下结果：

```
C:\DOCUME~1\ADMINI~1\LOCALS~1\Temp\concordion\specs\tutorialspoint\System.html
Successes: 1, Failures: 0
```

`System.html` 是 Concordion 测试运行的输出。

![Concordion返回对象输出](img/3cf47d13f6faedba95c1b649b603d0a1.png)