# EasyMock - 不同的调用

EasyMock 提供了以下附加方法来改变预期的调用计数。

*   `times(int min, int max)` - 期望在最小和最大调用之间。
*   `atLeastOnce()` - 期望至少一次调用。
*   `anyTimes()` - 期望调用次数不受限制。

## 时间示例（最小，最大）

### 步骤1：创建接口`CalculatorService`以提供数学函数

*文件：`CalculatorService.java`*

```java
public interface CalculatorService {
   public double add(double input1, double input2);
   public double subtract(double input1, double input2);
   public double multiply(double input1, double input2);
   public double divide(double input1, double input2);
   public void serviceUsed();
}
```

### 第2步：创建一个JAVA类来表示`MathApplication`

*文件：`MathApplication.java`*

```java
public class MathApplication {
   private CalculatorService calcService;
   public void setCalculatorService(CalculatorService calcService){
      this.calcService = calcService;
   }
   public double add(double input1, double input2){
      calcService.serviceUsed();
      calcService.serviceUsed();
      calcService.serviceUsed();   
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

### 步骤 3：测试 `MathApplication` 类

让我们通过向其中注入`calculatorService` 的模拟来测试`MathApplication` 类。模拟将由 `EasyMock` 创建。

*文件：`MathApplicationTester.java`*

```java
import org.easymock.EasyMock;
import org.easymock.EasyMockRunner;
import org.easymock.Mock;
import org.easymock.TestSubject;
import org.junit.Assert;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;

// @RunWith attaches a runner with the test class to initialize the test data
@RunWith(EasyMockRunner.class)
public class MathApplicationTester {
   // @TestSubject annotation is used to identify class which is going to use the mock object
   @TestSubject
   MathApplication mathApplication = new MathApplication();

   //@Mock annotation is used to create the mock object to be injected
   @Mock
   CalculatorService calcService;

   @Test
   public void testAdd(){
      //add the behavior of calc service to add two numbers
      EasyMock.expect(calcService.add(10.0,20.0)).andReturn(30.00);
      calcService.serviceUsed();
      EasyMock.expectLastCall().times(1,3);

      //activate the mock
      EasyMock.replay(calcService);	

      //test the add functionality
      Assert.assertEquals(mathApplication.add(10.0, 20.0),30.0,0);

      //verify call to calcService is made or not
      EasyMock.verify(calcService);
   }
}
```

### 步骤 4：执行测试用例

在`C:\> EasyMock_WORKSPACE`中创建一个名为 `TestRunner` 的 java 类文件来执行测试用例

*文件：`TestRunner.java`*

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

### 第 5 步：验证结果

使用`javac`编译器编译类，如下所示 -

```
C:\EasyMock_WORKSPACE>javac Calculator Service.java Math Application.java Math Application Tester.java Test Runner.java
```

现在运行测试运行程序来查看结果 -

```
C:\EasyMock_WORKSPACE>java TestRunner
```

### 输出

验证输出。

```
true
```

## `atLeastOnce` 示例

### 步骤1：创建一个名为`CalculatorService`的接口来提供数学函数

*文件：`CalculatorService.java`*

```java
public interface CalculatorService {
   public double add(double input1, double input2);
   public double subtract(double input1, double input2);
   public double multiply(double input1, double input2);
   public double divide(double input1, double input2);
   public void serviceUsed();
}
```

### 第2步：创建一个JAVA类来表示`MathApplication`

*文件：`MathApplication.java`*

```java
public class MathApplication {
   private CalculatorService calcService;
   public void setCalculatorService(CalculatorService calcService){
      this.calcService = calcService;
   }
   public double add(double input1, double input2){
      calcService.serviceUsed();
      calcService.serviceUsed(); 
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

### 步骤 3：测试 `MathApplication` 类

让我们通过向其中注入`calculatorService` 的模拟来测试`MathApplication` 类。模拟将由 `EasyMock` 创建。

*文件：`MathApplicationTester.java`*

```java
import org.easymock.EasyMock;
import org.easymock.EasyMockRunner;
import org.easymock.Mock;
import org.easymock.TestSubject;
import org.junit.Assert;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;

// @RunWith attaches a runner with the test class to initialize the test data
@RunWith(EasyMockRunner.class)
public class MathApplicationTester {
   // @TestSubject annotation is used to identify class which is going to use the mock object
   @TestSubject
   MathApplication mathApplication = new MathApplication();

   //@Mock annotation is used to create the mock object to be injected
   @Mock
   CalculatorService calcService;

   @Test
   public void testAdd(){
      //add the behavior of calc service to add two numbers
      EasyMock.expect(calcService.add(10.0,20.0)).andReturn(30.00);
      calcService.serviceUsed();
      EasyMock.expectLastCall().atLeastOnce();

      //activate the mock
      EasyMock.replay(calcService);	

      //test the add functionality
      Assert.assertEquals(mathApplication.add(10.0, 20.0),30.0,0);

      //verify call to calcService is made or not
      EasyMock.verify(calcService);
   }
}
```

### 步骤 4：执行测试用例

在`C:\> EasyMock_WORKSPACE`中创建一个名为 `TestRunner` 的 java 类文件来执行测试用例。

*文件：`TestRunner.java`*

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

### 第 5 步：验证结果

使用`javac`编译器编译类，如下所示 -

```
C:\EasyMock_WORKSPACE>javac Calculator Service.java Math Application.java Math Application Tester.java Test Runner.java
```

现在运行测试运行程序来查看结果 -

```
C:\EasyMock_WORKSPACE>java TestRunner
```

### 输出

验证输出。

```
true
```

# 任何时间的示例

## 步骤1：创建一个名为`CalculatorService`的接口来提供数学函数

*文件：`CalculatorService.java`*

```
public interface CalculatorService {
   public double add(double input1, double input2);
   public double subtract(double input1, double input2);
   public double multiply(double input1, double input2);
   public double divide(double input1, double input2);
   public void serviceUsed();
}
```

## 第2步：创建一个`JAVA`类来表示`MathApplication`

*文件：`MathApplication.java`*

```
public class MathApplication {
   private CalculatorService calcService;
   public void setCalculatorService(CalculatorService calcService){
      this.calcService = calcService;
   }
   public double add(double input1, double input2){
      calcService.serviceUsed();
      calcService.serviceUsed(); 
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

## 步骤 3：测试 `MathApplication` 类

让我们通过向其中注入`calculatorService` 的模拟来测试`MathApplication` 类。模拟将由 `EasyMock` 创建。

*文件：`MathApplicationTester.java`*

```
import org.easymock.EasyMock;
import org.easymock.EasyMockRunner;
import org.easymock.Mock;
import org.easymock.TestSubject;
import org.junit.Assert;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;

// @RunWith attaches a runner with the test class to initialize the test data
@RunWith(EasyMockRunner.class)
public class MathApplicationTester {
   // @TestSubject annotation is used to identify class which is going to use the mock object
   @TestSubject
   MathApplication mathApplication = new MathApplication();

   //@Mock annotation is used to create the mock object to be injected
   @Mock
   CalculatorService calcService;

   @Test
   public void testAdd(){
      //add the behavior of calc service to add two numbers
      EasyMock.expect(calcService.add(10.0,20.0)).andReturn(30.00);
      calcService.serviceUsed();
      EasyMock.expectLastCall().anyTimes();

      //activate the mock
      EasyMock.replay(calcService);	

      //test the add functionality
      Assert.assertEquals(mathApplication.add(10.0, 20.0),30.0,0);

      //verify call to calcService is made or not
      EasyMock.verify(calcService);
   }
}
```

## 步骤 4：执行测试用例

在`C:\> EasyMock_WORKSPACE`中创建一个名为 `TestRunner` 的 `java` 类文件来执行测试用例。

*文件：`TestRunner.java`*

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

## 第 5 步：验证结果

使用`javac`编译器编译类，如下所示：

```
C:\EasyMock_WORKSPACE>javac Calculator Service.java Math Application.java Math Application Tester.java Test Runner.java
```

现在运行测试运行程序来查看结果：

```
C:\EasyMock_WORKSPACE>java TestRunner
```

## 输出

验证输出。

```
true
```