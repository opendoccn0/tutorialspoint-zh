# JUnit - 执行测试

* * *

测试用例使用**JUnitCore**类执行。JUnitCore 是运行测试的外观。它支持运行 JUnit 4 测试、JUnit 3.8.x 测试和混合测试。要从命令行运行测试，请运行 java org.junit.runner.JUnitCore <TestClass>。对于一次性测试运行，请使用静态方法 runClasses(Class[])。

**以下是org.junit.runner.JUnitCore**类的声明：

```
public class JUnitCore extends java.lang.Object

```

这里我们将看到如何在 JUnitCore 的帮助下执行测试。

## 创建一个类

创建一个要测试的 java 类，例如**MessageUtil.java**，位于 C:\>JUNIT_WORKSPACE 中。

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

}  

```

## 创建测试用例类

*   创建一个 java 测试类，例如 TestJunit.java。

*   将测试方法 testPrintMessage() 添加到您的测试类中。

*   将注释@Test 添加到方法testPrintMessage() 中。

*   使用JUnit的assertEquals API实现测试条件并检查条件。

**在 C:\>JUNIT_WORKSPACE 中创建名为TestJunit.java**的 java 类文件。

```
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class TestJunit {

   String message = "Hello World";	
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testPrintMessage() {
      assertEquals(message,messageUtil.printMessage());
   }
}

```

## 创建测试运行器类

**现在在 C:\>JUNIT_WORKSPACE 中创建一个名为TestRunner.java**的 java 类文件来执行测试用例。它导入 JUnitCore 类并使用 runClasses() 方法，该方法将测试类名称作为其参数。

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

使用 javac 编译测试用例和测试运行器类。

```
C:\JUNIT_WORKSPACE>javac MessageUtil.java TestJunit.java TestRunner.java

```

现在运行测试运行程序，它将运行提供的测试用例类中定义的测试用例。

```
C:\JUNIT_WORKSPACE>java TestRunner

```

验证输出。

```
Hello World
true

```