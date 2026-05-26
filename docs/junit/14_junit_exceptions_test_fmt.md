# JUnit - 异常测试

JUnit 提供了跟踪代码异常处理的选项。您可以测试代码是否引发所需的异常。`expected` 参数与 `@Test` 注释一起使用。让我们看看 `@Test(expected)` 的实际效果。

## 创建一个类

创建一个要测试的 Java 类，例如 `C:\> JUNIT_WORKSPACE` 中的 `MessageUtil.java`。

在 `printMessage()` 方法中添加错误条件。

```java
/*
* This class prints the given message on console.
*/

public class MessageUtil {

   private String message;

   //Constructor
   //@param message to be printed
   public MessageUtil(String message){
      this.message = message; 
   }

   // prints the message
   public void printMessage(){
      System.out.println(message);
      int a = 0;
      int b = 1/a;
   }

   // add "Hi!" to the message
   public String salutationMessage(){
      message = "Hi!" + message;
      System.out.println(message);
      return message;
   }   
}
```

## 创建测试用例类

创建一个名为 `TestJunit.java` 的 Java 测试类。将预期异常 `ArithmeticException` 添加到 `testPrintMessage()` 测试用例。

在 `C:\>JUNIT_WORKSPACE` 中创建名为 `TestJunit.java` 的 Java 类文件。

```java
import org.junit.Test;
import org.junit.Ignore;
import static org.junit.Assert.assertEquals;

public class TestJunit {

   String message = "Robert";	
   MessageUtil messageUtil = new MessageUtil(message);

   @Test(expected = ArithmeticException.class)
   public void testPrintMessage() {	
      System.out.println("Inside testPrintMessage()");     
      messageUtil.printMessage();     
   }

   @Test
   public void testSalutationMessage() {
      System.out.println("Inside testSalutationMessage()");
      message = "Hi!" + "Robert";
      assertEquals(message,messageUtil.salutationMessage());
   }
}
```

## 创建测试运行器类

在 `C:\>JUNIT_WORKSPACE` 中创建一个名为 `TestRunner.java` 的 Java 类文件来执行测试用例。

```java
import org.junit.runner.JUnitCore;
import org.junit.runner.Result;
import org.junit.runner.notification.Failure;

public class TestRunner {
   public static void main(String[] args) {
      Result result = JUnitCore.runClasses(TestJunit.class);

      for (Failure failure : result.getFailures()) {
         System.out.println(failure.toString());
      }

      System.out.println(result.wasSuccessful());
   }
}
```

使用 `javac` 编译 `MessageUtil`、测试用例和测试运行器类。

```bash
C:\JUNIT_WORKSPACE>javac MessageUtil.java TestJunit.java TestRunner.java
```

现在运行测试运行程序，它将运行提供的测试用例类中定义的测试用例。

```bash
C:\JUNIT_WORKSPACE>java TestRunner
```

验证输出。`testPrintMessage()` 测试用例将通过。

```
Inside testPrintMessage()
Robert
Inside testSalutationMessage()
Hi!Robert
true
```