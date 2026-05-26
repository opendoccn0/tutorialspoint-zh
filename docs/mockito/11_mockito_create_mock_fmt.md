# Mockito - 创建模拟

到目前为止，我们已经使用注释来创建模拟。Mockito 提供了各种方法来创建模拟对象。`mock()` 创建模拟，而不关心模拟在其操作的适当过程中将进行的方法调用的顺序。

## 句法

```java
calcService = mock(CalculatorService.class);
```

## 例子

### 步骤 1 - 创建一个名为 `CalculatorService` 的接口来提供数学函数

***文件：CalculatorService.java***

```java
public interface CalculatorService {
   public double add(double input1, double input2);
   public double subtract(double input1, double input2);
   public double multiply(double input1, double input2);
   public double divide(double input1, double input2);
}
```

### 步骤 2 - 创建一个 JAVA 类来表示 `MathApplication`

***文件：MathApplication.java***

```java
public class MathApplication {
   private CalculatorService calcService;

   public void setCalculatorService(CalculatorService calcService){
      this.calcService = calcService;
   }

   public double add(double input1, double input2){
      return calcService.add(input1, input2);		
   }

   public double subtract(double input1, double input2){
      return calcService.subtract(input1, input2);
   }

   public double multiply(double input1, double input2){
      return calcService.multiply(input1, input2);
   }

   public double divide(double input1, double input2){
      return calcService.divide(input1, input2);
   }
}
```

### 步骤 3 - 测试 `MathApplication` 类

让我们通过向其中注入 `calculatorService` 的模拟来测试 `MathApplication` 类。Mock 将由 Mockito 创建。

这里我们通过 `when()` 向模拟对象添加了两个模拟方法调用 `add()` 和 `subtract()`。然而在测试过程中，我们在调用 `add()` 之前调用了 `minus()`。当我们使用 `create()` 创建模拟对象时，方法的执行顺序并不重要。

***文件：MathApplicationTester.java***

```java
package com.tutorialspoint.mock;

import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import org.junit.Assert;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.mockito.runners.MockitoJUnitRunner;

// @RunWith attaches a runner with the test class to initialize the test data
@RunWith(MockitoJUnitRunner.class)
public class MathApplicationTester {

   private MathApplication mathApplication;
   private CalculatorService calcService;

   @Before
   public void setUp(){
      mathApplication = new MathApplication();
      calcService = mock(CalculatorService.class);
      mathApplication.setCalculatorService(calcService);
   }

   @Test
   public void testAddAndSubtract(){

      //add the behavior to add numbers
      when(calcService.add(20.0,10.0)).thenReturn(30.0);

      //subtract the behavior to subtract numbers
      when(calcService.subtract(20.0,10.0)).thenReturn(10.0);

      //test the subtract functionality
      Assert.assertEquals(mathApplication.subtract(20.0, 10.0),10.0,0);

      //test the add functionality
      Assert.assertEquals(mathApplication.add(20.0, 10.0),30.0,0);

      //verify call to calcService is made or not
      verify(calcService).add(20.0,10.0);
      verify(calcService).subtract(20.0,10.0);
   }
}
```

### 步骤 4 - 执行测试用例

在 `C:\> Mockito_WORKSPACE` 中创建一个名为 `TestRunner` 的 java 类文件来执行测试用例。

***文件：TestRunner.java***

```java
import org.junit.runner.JUnitCore;
import org.junit.runner.Result;
import org.junit.runner.notification.Failure;

public class TestRunner {
   public static void main(String[] args) {
      Result result = JUnitCore.runClasses(MathApplicationTester.class);

      for (Failure failure : result.getFailures()) {
         System.out.println(failure.toString());
      }

      System.out.println(result.wasSuccessful());
   }
}
```

### 步骤 5 - 验证结果

使用 `javac` 编译器编译类，如下所示：

```shell
C:\Mockito_WORKSPACE>javac CalculatorService.java MathApplication.java MathApplicationTester.java TestRunner.java
```

现在运行测试运行程序来查看结果：

```shell
C:\Mockito_WORKSPACE>java TestRunner
```

验证输出：

```
true
```