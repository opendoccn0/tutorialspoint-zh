# Concordion - 执行命令

Concordion执行命令用于运行Concordion夹具的操作。考虑以下要求 -

```
The sum of two numbers 2 and 3 will be 5.
```

如果我们想为一个 `sum` 函数编写一个规范，它接受两个数字并输出它们的和，那么规范将如下 -

```
<p>The Sum of two numbers <span concordion:set = "#firstNumber">2</span> and 
   <span concordion:set = "#secondNumber">3</span> will be
   <span concordion:execute = "#result = sum(#firstNumber, #secondNumber)">
   </span><span concordion:assertEquals = "#result">5</span>.</p>
```

当 Concordion 解析文档时，它将设置一个临时变量 `#firstNumber` 为值“2”，`#secondNumber` 为值“3”，然后使用 `execute` 执行参数为 `#firstNumber` 和 `#secondNumber` 的 `sum()` 方法。命令并将结果设置到 `#result` 变量中，并检查 `#result` 变量是否等于“5”。

## 例子

让我们有一个可用的 Eclipse IDE，并按照下面给出的步骤创建一个 Concordion 应用程序 -

| 步 | 描述 |
| --- | --- |
| 1 | 创建一个名为 `concordion` 的项目，并在创建的项目中的 `src` 文件夹下创建一个包 `com.tutorialspoint`。 |
| 2 | 使用 `添加外部 JAR` 选项添加所需的 Concordion 库，如 `Concordion - 第一个应用程序` 章节中所述。 |
| 3 | 在 `com.tutorialspoint` 包下创建Java类 `System`。 |
| 4 | 在 `specs.tutorialspoint` 包下创建Fixture类 `SystemFixture`。 |
| 5 | 在 `specs.tutorialspoint` 包下创建规范html `System.html`。 |
| 6 | 最后一步是创建所有 Java 文件和规范文件的内容并运行应用程序，如下所述。 |

这是 `System.java` 文件的内容 -

```
package com.tutorialspoint;
public class System {
   public int sum(int firstNumber, int secondNumber) {
      return firstNumber + secondNumber;
   }
}
```

以下是 `SystemFixture.java` 文件的内容 -

```
package specs.tutorialspoint;

import org.concordion.integration.junit4.ConcordionRunner;
import org.junit.runner.RunWith;
import com.tutorialspoint.System;

@RunWith(ConcordionRunner.class)

public class SystemFixture {
   System system = new System();
   public int sum(int firstNumber, int secondNumber) {
      return system.sum(firstNumber, secondNumber);
   }
}
```

以下是 `System.html` 文件的内容 -

```
<html xmlns:concordion = "http://www.concordion.org/2007/concordion">
   <head>
      <link href = "../concordion.css" rel = "stylesheet" type = "text/css" />
   </head>

<body>
      <h1>Calculator Specifications</h1>
      <p>We are building online calculator support in our website.</p>
      <p>Following is the requirement to add two numbers:</p>

<div class = "example">
         <h3>Example</h3>
         <p>The Sum of two numbers <span concordion:set = "#firstNumber">2</span> 
            and <span concordion:set = "#secondNumber">3</span> will be 
            <span concordion:execute = "#result = sum(#firstNumber, #secondNumber)">
            </span><span concordion:assertEquals = "#result">5</span>.</p>
      </div>

</body>

</html>
```

创建完源文件和规范文件后，让我们将应用程序作为 JUnit 测试运行。如果您的应用程序一切正常，那么它将产生以下结果 -

```
C:\DOCUME~1\ADMINI~1\LOCALS~1\Temp\concordion\specs\tutorialspoint\System.html
Successes: 1, Failures: 0
```

`System.html` 是 Concordion 测试运行的输出。

![concordion 执行命令输出](img/adfe07357441407ac01781a99443831e.png)