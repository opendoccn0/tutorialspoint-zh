# Mockito - 重置模拟

Mockito 提供了重置模拟的功能，以便以后可以重用。看一下下面的代码片段。

```
//reset mock
reset(calcService);
```

这里我们重置了模拟对象。`MathApplication` 使用 `calcService`，重置模拟后，使用模拟方法将导致测试失败。

## 例子

### **步骤 1 - 创建一个名为 `CalculatorService` 的接口来提供数学函数**

***文件：`CalculatorService.java`***

```
public interface CalculatorService {
   public double add(double input1, double input2);
   public double subtract(double input1, double input2);
   public double multiply(double input1, double input2);
   public double divide(double input1, double input2);
}
```

### **步骤 2 - 创建一个 JAVA 类来表示 `MathApplication`**

***文件：`MathApplication.java`***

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

### **步骤 3 - 测试 `MathApplication` 类**

让我们通过向其中注入 `calculatorService` 的模拟来测试 `MathApplication` 类。Mock 将由 Mockito 创建。

***文件：`MathApplicationTester.java`***

```
package com.tutorialspoint.mock;

import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.mockito.Mockito.reset;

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

      //test the add functionality
      Assert.assertEquals(mathApplication.add(20.0, 10.0),30.0,0);

      //reset the mock	  
      reset(calcService);

      //test the add functionality after resetting the mock
      Assert.assertEquals(mathApplication.add(20.0, 10.0),30.0,0);   
   }
}
```

### **步骤 4 - 执行测试用例**

在 `C:\> Mockito_WORKSPACE` 中创建一个名为 `TestRunner` 的 java 类文件来执行测试用例。

***文件：`TestRunner.java`***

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

### **步骤 5 - 验证结果**

使用 `javac` 编译器编译类，如下所示 -

```
C:\Mockito_WORKSPACE>javac CalculatorService.java MathApplication.java MathApplicationTester.java TestRunner.java
```

现在运行测试运行程序来查看结果 -

```
C:\Mockito_WORKSPACE>java TestRunner
```

验证输出。

```
testAddAndSubtract(MathApplicationTester): expected:<0.0> but was:<30.0>
false
```