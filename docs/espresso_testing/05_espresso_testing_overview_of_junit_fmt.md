# Espresso 测试框架 - JUnit 概述

在本章中，让我们了解`JUnit`的基础知识，JUnit 是 Java 社区开发的流行单元测试框架，espresso 测试框架就是在此基础上构建的。

`JUnit`是 Java 应用程序单元测试的事实上的标准。尽管它在单元测试中很受欢迎，但它也为仪器测试提供了完整的支持和规定。Espresso 测试库扩展了必要的 JUnit 类以支持基于 Android 的仪器测试。

## 编写一个简单的单元测试

让我们创建一个 Java 类`Computation` (`Computation.java`) 并编写简单的数学运算、`求和`和`乘法`。然后，我们将使用`JUnit`编写测试用例并通过运行测试用例来检查它。

*   启动 Android Studio。
*   打开上一章中创建的`HelloWorldApp`。
*   在`app/src/main/java/com/tutorialspoint/espressosamples/helloworldapp/`中创建一个文件`Computation.java`并编写两个函数 – `Sum`和`Multiply`，如下所示，

```java
package com.tutorialspoint.espressosamples.helloworldapp;
public class Computation {
   public Computation() {}
   public int Sum(int a, int b) {
      return a + b;
   }
   public int Multiply(int a, int b) {
      return a * b;
   }
}
```

*   在`app/src/test/java/com/tutorialspoint/espressosamples/helloworldapp`中创建文件`ComputationUnitTest.java`并编写单元测试用例来测试`Sum`和`Multiply`功能，如下所示

```java
package com.tutorialspoint.espressosamples.helloworldapp;
import org.junit.Test;
import static org.junit.Assert.assertEquals;
public class ComputationUnitTest {
   @Test
   public void sum_isCorrect() {
      Computation computation = new Computation();
      assertEquals(4, computation.Sum(2,2));
   }
   @Test
   public void multiply_isCorrect() {
      Computation computation = new Computation();
      assertEquals(4, computation.Multiply(2,2));
   }
}
```

在这里，我们使用了两个新术语—— `@Test`和`assertEquals`。一般来说，JUnit 使用 Java 注释来标识类中的测试用例以及有关如何执行测试用例的信息。`@Test`就是这样一种 Java 注释，它指定特定函数是一个 junit 测试用例。`assertEquals`是一个断言第一个参数（期望值）和第二个参数（计算值）相等且相同的函数。`JUnit`针对不同的测试场景提供了多种断言方法。

*   现在，通过右键单击该类并调用“运行‘ComputationUnitTest’”选项，在 Android studio 中运行`ComputationUnitTest`，如上一章所述。这将运行单元测试用例并报告成功。

计算单元测试结果如下所示 -

![计算单元测试](img/15ebaee18b27d919e3b2e9453f316fb8.png)

## 注释

`JUnit`框架广泛使用注释。一些重要的注释如下 -

*   `@Test`
*   `@Before`
*   `@After`
*   `@BeforeClass`
*   `@AfterClass`
*   `@Rule`

### `@Test`注解

`@Test`是`JUnit`框架中非常重要的注解。`@Test`用于区分普通方法和测试用例方法。一旦一个方法被`@Test`注解修饰，那么该特定方法就被视为一个`测试用例`，并将由`JUnit Runner`运行。`JUnit Runner`是一个特殊的类，用于查找并运行java 类中可用的`JUnit`测试用例。目前，我们使用`Android Studio`的内置选项来运行单元测试（进而运行`JUnit Runner`）。示例代码如下，

```java
package com.tutorialspoint.espressosamples.helloworldapp;
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class ComputationUnitTest {
   @Test
   public void multiply_isCorrect() {
      Computation computation = new Computation();
      assertEquals(4, computation.Multiply(2,2));
   }
}
```

### `@Before`

`@Before`注释用于引用一个方法，需要在运行特定测试类中可用的任何测试方法之前调用该方法。例如，在我们的示例中，可以在单独的方法中创建`Computation`对象，并使用`@Before`进行注释，以便它将在`sum_isCorrect`和`multiply_isCorrect`测试用例之前运行。完整代码如下，

```java
package com.tutorialspoint.espressosamples.helloworldapp;
import org.junit.Before;
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class ComputationUnitTest {
   Computation computation = null;
   @Before
   public void CreateComputationObject() {
      this.computation = new Computation();
   }
   @Test
   public void sum_isCorrect() {
      assertEquals(4, this.computation.Sum(2,2));
   }
   @Test
   public void multiply_isCorrect() {
      assertEquals(4, this.computation.Multiply(2,2));
   }
}
```

### `@After`

`@After`与`@Before`类似，但是用`@After`注解的方法将在每个测试用例运行后被调用或执行。示例代码如下，

```java
package com.tutorialspoint.espressosamples.helloworldapp;
import org.junit.After;
import org.junit.Before;
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class ComputationUnitTest {
   Computation computation = null;
   @Before
   public void CreateComputationObject() {
      this.computation = new Computation();
   }
   @After
   public void DestroyComputationObject() {
      this.computation = null;
   }
   @Test
   public void sum_isCorrect() {
      assertEquals(4, this.computation.Sum(2,2));
   }
   @Test
   public void multiply_isCorrect() {
      assertEquals(4, this.computation.Multiply(2,2));
   }
}
```

### `@BeforeClass`

`@BeforeClass`与`@Before`类似，但是用`@BeforeClass`注解的方法只会在运行特定类中的所有测试用例之前调用或执行一次。创建资源密集型对象（例如数据库连接对象）很有用。这将减少执行测试用例集合的时间。此方法需要是静态的才能正常工作。在我们的示例中，我们可以在运行所有测试用例之前创建一次计算对象，如下所示，

```java
package com.tutorialspoint.espressosamples.helloworldapp;
import org.junit.BeforeClass;
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class ComputationUnitTest {
   private static Computation computation = null;
   @BeforeClass
   public static void CreateComputationObject() {
      computation = new Computation();
   }
   @Test
   public void sum_isCorrect() {
      assertEquals(4, computation.Sum(2,2));
   }
   @Test
   public void multiply_isCorrect() {
      assertEquals(4, computation.Multiply(2,2));
   }
}
```

### `@AfterClass`

`@AfterClass`与`@BeforeClass`类似，但是用`@AfterClass`注解的方法只会在特定类中的所有测试用例运行后被调用或执行一次。此方法也需要静态才能正常工作。示例代码如下 -

```java
package com.tutorialspoint.espressosamples.helloworldapp;
import org.junit.AfterClass;
import org.junit.BeforeClass;
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class ComputationUnitTest {
   private static Computation computation = null;
   @BeforeClass
   public static void CreateComputationObject() {
      computation = new Computation();
   }
   @AfterClass
   public static void DestroyComputationObject() {
      computation = null;
   }
   @Test
   public void sum_isCorrect() {
      assertEquals(4, computation.Sum(2,2));
   }
   @Test
   public void multiply_isCorrect() {
      assertEquals(4, computation.Multiply(2,2));
   }
}
```

### `@Rule`

`@Rule`注解是`JUnit`的亮点之一。它用于向测试用例添加Behave。我们只能注释`TestRule`类型的字段。它实际上提供了`@Before`和`@After`注释提供的功能集，但以高效且可重用的方式提供。例如，我们可能需要一个临时文件夹来存储测试用例期间的一些数据。通常，我们需要在运行测试用例之前创建一个临时文件夹（使用`@Before`或`@BeforeClass`注释）并在测试用例运行后销毁它（使用`@After`或`@AfterClass`注释）。相反，我们可以使用`JUnit`框架提供的`TemporaryFolder`（类型为`TestRule`）类为所有测试用例创建一个临时文件夹，并且该临时文件夹将在测试用例运行时被删除。我们需要创建一个`TemporaryFolder`类型的新变量，并需要使用`@Rule`进行注释，如下所示，

```java
package com.tutorialspoint.espressosamples.helloworldapp;

import org.junit.AfterClass;
import org.junit.BeforeClass;
import org.junit.Rule;
import org.junit.Test;
import org.junit.rules.TemporaryFolder;
import java.io.File;
import java.io.IOException;
import static junit.framework.TestCase.assertTrue;
import static org.junit.Assert.assertEquals;

public class ComputationUnitTest {
   private static Computation computation = null;
   @Rule
   public TemporaryFolder folder = new TemporaryFolder();
   @Test
   public void file_isCreated() throws IOException {
      folder.newFolder("MyTestFolder");
      File testFile = folder.newFile("MyTestFile.txt");
      assertTrue(testFile.exists());
   }
   @BeforeClass
   public static void CreateComputationObject() {
      computation = new Computation();
   }
   @AfterClass
   public static void DestroyComputationObject() {
      computation = null;
   }
   @Test
   public void sum_isCorrect() {
      assertEquals(4, computation.Sum(2,2));
   }
   @Test
   public void multiply_isCorrect() {
      assertEquals(4, computation.Multiply(2,2));
   }
}
```

## 执行顺序

在`JUnit`中，带有不同注解的方法将按照特定顺序执行，如下所示：

*   `@BeforeClass`
*   `@Rule`
*   `@Before`
*   `@Test`
*   `@After`
*   `@AfterClass`

## 断言

断言是检查测试用例的期望值与测试用例结果的实际值是否匹配的一种方法。`JUnit`针对不同场景提供断言；下面列出了一些重要的断言 -

*   `fail()` - 显式地使测试用例失败。
*   `assertTrue(boolean test_condition)` - 检查`test_condition`是否为`true`
*   `assertFalse(boolean test_condition)` - 检查`test_condition`是否为`false`
*   `assertEquals(expected, actual)` - 检查两个值是否相等
*   `assertNull(object)` - 检查对象是否为空
*   `assertNotNull(object)` - 检查对象是否不为空
*   `assertSame(expected,actual)` - 检查两者是否引用相同的对象。
*   `assertNotSame(expected,actual)` - 检查两者是否引用不同的对象。