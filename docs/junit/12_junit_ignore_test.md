# JUnit - 忽略测试

* * *

有时，我们的代码在运行测试用例时还没有完全准备好。结果，测试用例失败。@Ignore注释在这种情况下很有帮助**。**

*   用@Ignore注释的测试方法将不会被执行。

*   如果一个测试类被@Ignore注解，那么它的任何测试方法都不会被执行。

现在让我们看看 @Ignore 的实际效果。

## 创建一个类

创建一个要测试的java类，例如C:\>JUNIT_WORKSPACE中的**MessageUtil.java 。**

```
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
   public String printMessage(){
      System.out.println(message);
      return message;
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

*   创建一个 java 测试类，例如 TestJunit.java。

*   将测试方法 testPrintMessage() 或 testSalutationMessage() 添加到您的测试类。

*   将注释 @Ignore 添加到方法 testPrintMessage()。

在 C:\ JUNIT_WORKSPACE 中创建名为**TestJunit.java**的 java 类文件。

```
import org.junit.Test;
import org.junit.Ignore;
import static org.junit.Assert.assertEquals;

public class TestJunit {

   String message = "Robert";	
   MessageUtil messageUtil = new MessageUtil(message);

   @Ignore
   @Test
   public void testPrintMessage() {
      System.out.println("Inside testPrintMessage()");
      message = "Robert";
      assertEquals(message,messageUtil.printMessage());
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

**在 C:\>JUNIT_WORKSPACE 中创建一个名为TestRunner.java**的 java 类文件来执行测试用例。

```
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

使用 javac 编译 MessageUtil、测试用例和测试运行器类。

```
C:\JUNIT_WORKSPACE>javac MessageUtil.java TestJunit.java TestRunner.java

```

现在运行测试运行程序，它不会运行提供的测试用例类中定义的 testPrintMessage() 测试用例。

```
C:\JUNIT_WORKSPACE>java TestRunner

```

验证输出。testPrintMessage() 测试用例未经过测试。

```
Inside testSalutationMessage()
Hi!Robert
true

```

现在，更新 C:\>JUNIT_WORKSPACE 中的 TestJunit 以忽略所有测试用例。在类级别添加@Ignore。

```
import org.junit.Test;
import org.junit.Ignore;
import static org.junit.Assert.assertEquals;

@Ignore
public class TestJunit {

   String message = "Robert";	
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testPrintMessage() {
      System.out.println("Inside testPrintMessage()");
      message = "Robert";
      assertEquals(message,messageUtil.printMessage());
   }

   @Test
   public void testSalutationMessage() {
      System.out.println("Inside testSalutationMessage()");
      message = "Hi!" + "Robert";
      assertEquals(message,messageUtil.salutationMessage());
   }

}

```

使用 javac 编译测试用例。

```
C:\JUNIT_WORKSPACE>javac TestJunit.java

```

保持您的测试运行程序不变，如下所示 -

```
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

现在运行测试运行程序，它不会运行提供的测试用例类中定义的任何测试用例。

```
C:\JUNIT_WORKSPACE>java TestRunner

```

验证输出。没有测试任何测试用例。

```
true

```