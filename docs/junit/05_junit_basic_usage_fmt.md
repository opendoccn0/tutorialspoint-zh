# JUnit - 基本用法

现在让我们通过一个基本示例来演示使用 JUnit 的逐步过程。

## 创建一个类

创建一个要测试的java类，例如`C:\>JUNIT_WORKSPACE`中的`MessageUtil.java`。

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
   public String printMessage(){
      System.out.println(message);
      return message;
   }   
}
```

## 创建测试用例类

- 创建一个 java 测试类，例如 `TestJunit.java`。
- 将测试方法 `testPrintMessage()` 添加到您的测试类中。
- 将注释 `@Test` 添加到方法 `testPrintMessage()`。
- 使用JUnit的 `assertEquals` API实现测试条件并检查条件。

在`C:\>JUNIT_WORKSPACE`中创建一个名为 `TestJunit.java` 的 java 类文件。

```java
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

- 创建一个 `TestRunner` java 类。
- 使用 JUnit 的 `JUnitCore` 类的 `runClasses` 方法来运行上面创建的测试类的测试用例。
- 获取结果对象中运行的测试用例的结果。
- 使用 `Result` 对象的 `getFailures()` 方法获取失败。
- 使用 `Result` 对象的 `wasSuccessful()` 方法获取 Success 结果。

在`C:\>JUNIT_WORKSPACE`中创建一个名为 `TestRunner.java` 的 java 类文件来执行测试用例。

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

现在更新`C:\>JUNIT_WORKSPACE`中的 `TestJunit` 以使测试失败。更改消息字符串。

```java
import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class TestJunit {

   String message = "Hello World";	
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testPrintMessage() {
      message = "New Word";
      assertEquals(message,messageUtil.printMessage());
   }
}
```

让我们保持其余类不变，并尝试运行相同的测试运行程序。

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

现在运行测试运行程序，它将运行提供的测试用例类中定义的测试用例。

```
C:\JUNIT_WORKSPACE>java TestRunner
```

验证输出。

```
Hello World
testPrintMessage(TestJunit): expected:<[New Wor]d> but was:<[Hello Worl]d>
false
```