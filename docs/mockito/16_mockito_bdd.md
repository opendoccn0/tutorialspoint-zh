# Mockito - Behave驱动开发

* * *

**Behave驱动开发是一种使用给定**、**何时**和**然后**格式作为测试方法的编写测试的风格。Mockito 提供了特殊的方法来做到这一点。看一下下面的代码片段。

```
//Given
given(calcService.add(20.0,10.0)).willReturn(30.0);

//when
double result = calcService.add(20.0,10.0);

//then
Assert.assertEquals(result,30.0,0);	     

```

这里我们使用BDDMockito 类的**给定方法而****不是**.

## 例子

**步骤 1 - 创建一个名为 CalculatorService 的接口来提供数学函数**

***文件：CalculatorService.java***

```
public interface CalculatorService {
   public double add(double input1, double input2);
   public double subtract(double input1, double input2);
   public double multiply(double input1, double input2);
   public double divide(double input1, double input2);
}

```

**步骤 2 - 创建一个 JAVA 类来表示 MathApplication**

***文件：MathApplication.java***

```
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

**步骤 3 - 测试 MathApplication 类**

让我们通过向其中注入calculatorService 的模拟来测试MathApplication 类。Mock 将由 Mockito 创建。

***文件：MathApplicationTester.java***

```
package com.tutorialspoint.mock;

import static org.mockito.BDDMockito.*;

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
   public void testAdd(){

      //Given
      given(calcService.add(20.0,10.0)).willReturn(30.0);

      //when
      double result = calcService.add(20.0,10.0);

      //then
      Assert.assertEquals(result,30.0,0);   
   }
}

```

**步骤 4 - 执行测试用例**

**在C:\> Mockito_WORKSPACE**中创建一个名为 TestRunner 的 java 类文件来执行测试用例。

***文件：TestRunner.java***

```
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

**第 5 步 - 验证结果**

**使用javac**编译器编译类，如下所示 -

```
C:\Mockito_WORKSPACE>javac CalculatorService.java MathApplication.
   java MathApplicationTester.java TestRunner.java

```

现在运行测试运行程序来查看结果 -

```
C:\Mockito_WORKSPACE>java TestRunner

```

验证输出。

```
true

```