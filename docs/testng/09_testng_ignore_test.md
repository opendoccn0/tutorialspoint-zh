# TestNG - 忽略测试

* * *

有时，我们的代码还没有准备好，并且为测试该方法/代码而编写的测试用例失败了。在这种情况下，注释**@Test(enabled = false)**有助于禁用此测试用例。

如果测试方法使用*@Test(enabled = false)*注解，则将绕过未准备好测试的测试用例。

现在，让我们看看 @Test(enabled = false) 的实际效果。

## 创建一个类

在**/work/testng/src**中创建一个要测试的 java 类，例如**MessageUtil.java**。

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
   public String printMessage() {
      System.out.println(message);
      return message;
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

*   在**/work/testng/src**中创建一个 java 测试类，例如**IgnoreTest.java**。

***   将测试方法 testPrintMessage() 和 testSalutationMessage() 添加到您的测试类中。

    *   将注释 @Test(enabled = false) 添加到方法 testPrintMessage() 中。** 

 ****以下是IgnoreTest.java**的内容。

```
import org.testng.Assert;
import org.testng.annotations.Test;

public class IgnoreTest {
   String message = "Manisha";
   MessageUtil messageUtil = new MessageUtil(message);

   @Test(enabled = false)
   public void testPrintMessage() {
      System.out.println("Inside testPrintMessage()");
      message = "Manisha";
      Assert.assertEquals(message, messageUtil.printMessage());
   }

   @Test
   public void testSalutationMessage() {
      System.out.println("Inside testSalutationMessage()");
      message = "Hi!" + "Manisha";
      Assert.assertEquals(message, messageUtil.salutationMessage());
   }
}

```

## 创建testng.xml

**在/work/testng/src**中创建 testng.xml以执行测试用例。

```
<?xml version = "1.0" encoding = "UTF-8"?>
<!DOCTYPE suite SYSTEM "http://testng.org/testng-1.0.dtd" >

<suite name = "Suite1">
   <test name = "test1">
      <classes>
         <class name = "IgnoreTest" />
      </classes>
   </test>
</suite>

```

使用 javac 编译 MessageUtil 和测试用例类。

```
/work/testng/src$ javac MessageUtil.java IgnoreTest.java

```

现在，运行 testng.xml，它不会运行在提供的测试用例类中定义的测试用例 testPrintMessage()。

```
/work/testng/src$ java org.testng.TestNG testng.xml

```

验证输出。testPrintMessage() 测试用例未经过测试。

```
Inside testSalutationMessage()
Hi!Manisha

===============================================
Suite1
Total tests run: 1, Failures: 0, Skips: 0
===============================================

```

您还可以忽略一组测试，这将在下一章中讨论。****