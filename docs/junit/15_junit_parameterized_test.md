# JUnit - 参数化测试

* * *

JUnit 4 引入了一项称为**参数化测试的**新功能。参数化测试允许开发人员使用不同的值一遍又一遍地运行相同的测试。创建参数化测试需要遵循五个步骤。

*   使用@RunWith(Parameterized.class)注释测试类。

*   创建一个用 @Parameters 注释的公共静态方法，该方法返回对象集合（作为数组）作为测试数据集。

*   创建一个公共构造函数，它接受相当于一“行”测试数据的内容。

*   为测试数据的每个“列”创建一个实例变量。

*   使用实例变量作为测试数据源创建测试用例。

每行数据都会调用一次测试用例。让我们看看实际的参数化测试。

## 创建一个类

创建一个要测试的 java 类，例如，在 C:\>JUNIT_WORKSPACE 中的**PrimeNumberChecker.java**。

```
public class PrimeNumberChecker {
   public Boolean validate(final Integer primeNumber) {
      for (int i = 2; i < (primeNumber / 2); i++) {
         if (primeNumber % i == 0) {
            return false;
         }
      }
      return true;
   }
}

```

## 创建参数化测试用例类

创建一个 java 测试类，例如**PrimeNumberCheckerTest.java**。**在 C:\>JUNIT_WORKSPACE 中创建名为PrimeNumberCheckerTest.java**的 java 类文件。

```
import java.util.Arrays;
import java.util.Collection;

import org.junit.Test;
import org.junit.Before;

import org.junit.runners.Parameterized;
import org.junit.runners.Parameterized.Parameters;
import org.junit.runner.RunWith;
import static org.junit.Assert.assertEquals;

@RunWith(Parameterized.class)
public class PrimeNumberCheckerTest {
   private Integer inputNumber;
   private Boolean expectedResult;
   private PrimeNumberChecker primeNumberChecker;

   @Before
   public void initialize() {
      primeNumberChecker = new PrimeNumberChecker();
   }

   // Each parameter should be placed as an argument here
   // Every time runner triggers, it will pass the arguments
   // from parameters we defined in primeNumbers() method

   public PrimeNumberCheckerTest(Integer inputNumber, Boolean expectedResult) {
      this.inputNumber = inputNumber;
      this.expectedResult = expectedResult;
   }

   @Parameterized.Parameters
   public static Collection primeNumbers() {
      return Arrays.asList(new Object[][] {
         { 2, true },
         { 6, false },
         { 19, true },
         { 22, false },
         { 23, true }
      });
   }

   // This test will run 4 times since we have 5 parameters defined
   @Test
   public void testPrimeNumberChecker() {
      System.out.println("Parameterized Number is : " + inputNumber);
      assertEquals(expectedResult, 
      primeNumberChecker.validate(inputNumber));
   }
}

```

## 创建测试运行器类

**在 C:\>JUNIT_WORKSPACE 中创建一个名为TestRunner.java**的 java 类文件来执行测试用例。

```
import org.junit.runner.JUnitCore;
import org.junit.runner.Result;
import org.junit.runner.notification.Failure;

public class TestRunner {
   public static void main(String[] args) {
      Result result = JUnitCore.runClasses(PrimeNumberCheckerTest.class);

      for (Failure failure : result.getFailures()) {
         System.out.println(failure.toString());
      }

      System.out.println(result.wasSuccessful());
   }
}  	

```

使用 javac 编译 PrimeNumberChecker、PrimeNumberCheckerTest 和 Test Runner 类。

```
C:\JUNIT_WORKSPACE>javac PrimeNumberChecker.java PrimeNumberCheckerTest.java
TestRunner.java

```

现在运行测试运行程序，它将运行提供的测试用例类中定义的测试用例。

```
C:\JUNIT_WORKSPACE>java TestRunner

```

验证输出。

```
Parameterized Number is : 2
Parameterized Number is : 6
Parameterized Number is : 19
Parameterized Number is : 22
Parameterized Number is : 23
true

```