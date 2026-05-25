# Mockito - 回调

* * *

Mockito 提供了一个 Answer 接口，允许使用通用接口进行存根。

## 句法

```
//add the behavior to add numbers
when(calcService.add(20.0,10.0)).thenAnswer(new Answer<Double>() {
   @Override
   public Double answer(InvocationOnMock invocation) throws Throwable {
      //get the arguments passed to mock
      Object[] args = invocation.getArguments();
      //get the mock 
      Object mock = invocation.getMock();	
      //return the result
      return 30.0;
   }
});

```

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

这里我们通过when()向模拟对象添加了一个模拟方法调用add()。然而在测试过程中，我们在调用 add() 之前调用了 minus()。当我们使用 Mockito.createStrictMock() 创建模拟对象时，该方法的执行顺序很重要。

***文件：MathApplicationTester.java***

```
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.mockito.Mockito.inOrder;

import org.junit.Assert;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.mockito.InOrder;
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

      //add the behavior to add numbers
      when(calcService.add(20.0,10.0)).thenAnswer(new Answer<Double>() {

         @Override
         public Double answer(InvocationOnMock invocation) throws Throwable {
            //get the arguments passed to mock
            Object[] args = invocation.getArguments();

            //get the mock 
            Object mock = invocation.getMock();	

            //return the result
            return 30.0;
         }
      });

      //test the add functionality
      Assert.assertEquals(mathApplication.add(20.0, 10.0),30.0,0);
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