# TestNG - 异常测试

* * *

TestNG 提供了跟踪代码异常处理的选项。您可以测试代码是否引发所需的异常。这里，**expectedExceptions**参数与 @Test 注释一起使用。现在，让我们看看**@Test(expectedExceptions) 的**实际效果。

## 创建一个类

在**/work/testng/src**中创建一个要测试的 java 类，例如**MessageUtil.java**。在 printMessage() 方法中添加错误条件。

 **```
/*
* This class prints the given message on console.
*/
public class MessageUtil {

   private String message;

   //Constructor
   //@param message to be printed
   public MessageUtil(String message) {
      this.message = message;
   }

   // prints the message
   public void printMessage() {
      System.out.println(message);
      int a =0;
      int b = 1/a;
   }

   // add "Hi!" to the message
   public String salutationMessage() {
      message = "Hi!" + message;
      System.out.println(message);
      return message;
   }
}

```

## 创建测试用例类

*   在**/work/testng/src**中创建一个 java 测试类，例如**ExpectedExceptionTest.java**。

***   将预期异常 ArithmeticException 添加到 testPrintMessage() 测试用例。** 

 ****以下是ExpectedExceptionTest.java**的内容。

```
import org.testng.Assert;
import org.testng.annotations.Test;

public class ExpectedExceptionTest {
   String message = "Manisha";
   MessageUtil messageUtil = new MessageUtil(message);

   @Test(expectedExceptions = ArithmeticException.class)
   public void testPrintMessage() {
      System.out.println("Inside testPrintMessage()");
      messageUtil.printMessage();
   }

   @Test
   public void testSalutationMessage() {
      System.out.println("Inside testSalutationMessage()");
      message = "Hi!" + "Manisha";
      Assert.assertEquals(message,messageUtil.salutationMessage());
   }
}

```

## 创建测试运行程序

**在/work/testng/src**中创建 testng.xml以执行测试用例。

```
<?xml version = "1.0" encoding = "UTF-8"?>
<!DOCTYPE suite SYSTEM "http://testng.org/testng-1.0.dtd" >

<suite name = "Suite1">
   <test name = "test1">
      <classes>
         <class name = "ExpectedExceptionTest" />
      </classes>
   </test>
</suite>

```

使用 javac 编译 MessageUtil、测试用例类。

```
/work/testng/src$ javac MessageUtil.java TestJunit.java

```

现在，运行测试运行程序，它将运行提供的测试用例类中定义的测试用例。

```
/work/testng/src$ java org.testng.TestNG testng.xml

```

验证输出。testPrintMessage() 测试用例将通过。

```
Inside testPrintMessage()
Manisha
Inside testSalutationMessage()
Hi!Manisha

===============================================
Suite1
Total tests run: 2, Failures: 0, Skips: 0
===============================================

```****