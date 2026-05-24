# JUnit - 套件测试

* * *

**测试套件**用于捆绑一些单元测试用例并将它们一起运行。在 JUnit 中，**@RunWith**和**@Suite**注释都用于运行套件测试。本章以具有两个测试类**TestJunit1**和**TestJunit2**的示例为例，它们使用测试套件一起运行。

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

**在 C:\>JUNIT_WORKSPACE 中创建名为TestJunit1.java**的 java 类文件。

```
import org.junit.Test;
import org.junit.Ignore;
import static org.junit.Assert.assertEquals;

public class TestJunit1 {

   String message = "Robert";	
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testPrintMessage() {	
      System.out.println("Inside testPrintMessage()");    
      assertEquals(message, messageUtil.printMessage());     
   }
}

```

**在 C:\>JUNIT_WORKSPACE 中创建名为TestJunit2.java**的 java 类文件。

```
import org.junit.Test;
import org.junit.Ignore;
import static org.junit.Assert.assertEquals;

public class TestJunit2 {

   String message = "Robert";	
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testSalutationMessage() {
      System.out.println("Inside testSalutationMessage()");
      message = "Hi!" + "Robert";
      assertEquals(message,messageUtil.salutationMessage());
   }
}

```

## 创建测试套件类

*   创建一个java类。
*   将 @RunWith(Suite.class) 注解附加到类上。
*   使用 @Suite.SuiteClasses 注释添加对 JUnit 测试类的引用。

**在 C:\>JUNIT_WORKSPACE 中创建一个名为TestSuite.java**的 java 类文件来执行测试用例。

```
import org.junit.runner.RunWith;
import org.junit.runners.Suite;

@RunWith(Suite.class)

@Suite.SuiteClasses({
   TestJunit1.class,
   TestJunit2.class
})

public class JunitTestSuite {   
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
      Result result = JUnitCore.runClasses(JunitTestSuite.class);

      for (Failure failure : result.getFailures()) {
         System.out.println(failure.toString());
      }

      System.out.println(result.wasSuccessful());
   }
}  	

```

使用 javac 编译所有 java 类。

```
C:\JUNIT_WORKSPACE>javac MessageUtil.java TestJunit1.java 
TestJunit2.java JunitTestSuite.java TestRunner.java

```

现在运行测试运行程序，它将运行提供的测试用例类中定义的测试用例。

```
C:\JUNIT_WORKSPACE>java TestRunner

```

验证输出。

```
Inside testPrintMessage()
Robert
Inside testSalutationMessage()
Hi Robert
true

```