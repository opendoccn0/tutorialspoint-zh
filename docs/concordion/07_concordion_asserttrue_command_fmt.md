# Concordion-assertTrue 命令

当装置需要知道预期结果以执行测试时，使用 Concordion `assertTrue` 命令。

考虑以下要求：

```
User Name : Robert De
The User name starts with R.
The User name starts with S == false.
```

如果我们想对用户名执行测试，检查用户名是否以R开头。

```
<p>User Name :<span concordion:set = "#userName">Robert De</span></p>
<p>The User name <span concordion:assertTrue = "#userName.startsWith(#letter)">starts
   with <b concordion:set = "#letter">R</b></span>.</p>
<p>The User name <span concordion:assertTrue = "#userName.startsWith(#letter)">starts
   with <b concordion:set = "#letter">S</b></span>.</p>
```

当 Concordion 解析文档时，它会将临时变量 `#userName` 设置为值“Robert De”。然后它将检查用户名是否以下一个命令中设置的 `#letter` 变量指定的字母开头。

## 例子

让我们有一个可用的 Eclipse IDE，并按照下面给出的步骤创建一个 Concordion 应用程序：

| 步 | 描述 |
| --- | --- |
| 1 | 创建一个名为 `concordion` 的项目，并在创建的项目中的 `src` 文件夹下创建一个包 `com.tutorialspoint`。 |
| 2 | 使用“添加外部 JAR”选项添加所需的 Concordion 库，如 `Concordion - 第一个应用程序` 章节中所述。 |
| 3 | 在 `com.tutorialspoint` 包下创建Java类 `System`。 |
| 4 | 在 `specs.tutorialspoint` 包下创建Fixture类 `SystemFixture`。 |
| 5 | 在 `specs.tutorialspoint` 包下创建规范html `System.html`。 |
| 6 | 最后一步是创建所有 Java 文件和规范文件的内容并运行应用程序，如下所述。 |

这是 `System.java` 文件的内容：

```
package com.tutorialspoint;
public class System {   
}
```

以下是 `SystemFixture.java` 文件的内容：

```
package specs.tutorialspoint;

import org.concordion.integration.junit4.ConcordionRunner;
import org.junit.runner.RunWith;

@RunWith(ConcordionRunner.class)

public class SystemFixture {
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
      <p>Following is the requirement to split full name of a logged in user to 
         its constituents by splitting name by whitespace:</p>

<div class = "example">      
         <h3>Example</h3>
         <p>User Name :<span concordion:set = "#userName">Robert De</span></p>
         <p>The User name <span concordion:assertTrue = "#userName.startsWith(#letter)">starts
            with <b concordion:set = "#letter">R</b></span>.</p>
         <p>The User name <span concordion:assertTrue = "#userName.startsWith(#letter)">starts
            with <b concordion:set = "#letter">S</b></span>.</p>          
      </div>

</body>

</html>
```

创建完源文件和规范文件后，让我们将应用程序作为 JUnit 测试运行。如果您的应用程序一切正常，那么它将产生以下结果：

```
C:\DOCUME~1\ADMINI~1\LOCALS~1\Temp\concordion\specs\tutorialspoint\System.html
Successes: 1, Failures: 1
```

`System.html` 是 Concordion 测试运行的输出。

![concordion assertTrue 命令输出](img/0f002c5283300ce731efa8cd28ba44d1.png)