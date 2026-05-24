# JUnit - 执行过程

* * *

本章解释了JUnit中方法的执行过程，定义了方法调用的顺序。下面通过示例讨论 JUnit 测试 API 方法的执行过程。

在C:\>JUNIT_WORKSPACE中创建一个名为ExecutionProcedureJunit.java的java类文件来测试注释。

```
import org.junit.After;
import org.junit.AfterClass;

import org.junit.Before;
import org.junit.BeforeClass;

import org.junit.Ignore;
import org.junit.Test;

public class ExecutionProcedureJunit {

   //execute only once, in the starting 
   @BeforeClass
   public static void beforeClass() {
      System.out.println("in before class");
   }

   //execute only once, in the end
   @AfterClass
   public static void  afterClass() {
      System.out.println("in after class");
   }

   //execute for each test, before executing test
   @Before
   public void before() {
      System.out.println("in before");
   }

   //execute for each test, after executing test
   @After
   public void after() {
      System.out.println("in after");
   }

   //test case 1
   @Test
   public void testCase1() {
      System.out.println("in test case 1");
   }

   //test case 2
   @Test
   public void testCase2() {
      System.out.println("in test case 2");
   }
}

```

**接下来，在C:\>JUNIT_WORKSPACE中创建一个名为TestRunner.java**的java类文件来执行注解。

```
import org.junit.runner.JUnitCore;
import org.junit.runner.Result;
import org.junit.runner.notification.Failure;

public class TestRunner {
   public static void main(String[] args) {
      Result result = JUnitCore.runClasses(ExecutionProcedureJunit.class);

      for (Failure failure : result.getFailures()) {
         System.out.println(failure.toString());
      }

      System.out.println(result.wasSuccessful());
   }
} 

```

使用 javac 编译测试用例和测试运行器类。

```
C:\JUNIT_WORKSPACE>javac ExecutionProcedureJunit.java TestRunner.java

```

现在运行测试运行程序，它将运行提供的测试用例类中定义的测试用例。

```
C:\JUNIT_WORKSPACE>java TestRunner

```

验证输出。

```
in before class
in before
in test case 1
in after
in before
in test case 2
in after
in after class

```

请参阅上面的输出。执行过程如下 -

*   首先，beforeClass()方法只执行一次。
*   afterClass() 方法仅执行一次。
*   before() 方法针对每个测试用例执行，但在执行测试用例之前。
*   after() 方法针对每个测试用例执行，但在测试用例执行之后执行。
*   在 before() 和 after() 之间，每个测试用例都会执行。