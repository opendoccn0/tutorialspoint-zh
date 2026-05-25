# TestNG - 套件测试

* * *

测试**套件**是旨在测试软件程序的一个Behave或一组Behave的测试用例的集合。在TestNG中，我们不能在测试源代码中定义一个套件，而是用一个XML文件来表示，因为套件是执行的特征。它还允许灵活配置要运行的*测试。*套件可以包含一个或多个测试，并由 <suite> 标签定义。

<suite> 是 testng.xml 的根标签。它描述了一个测试套件，该套件又由多个 <test> 部分组成。

下表列出了 <suite> 接受的所有合法属性。

| 先生。 | 属性及描述 |
| 1 | **姓名**这间套房的名称。它是一个**强制**属性。 |
| 2 | **冗长的**此次运行的级别或详细程度。 |
| 3 | **平行线**TestNG 是否应该运行不同的线程来运行该套件。 |
| 4 | **线程数**如果启用并行模式，则要使用的线程数（否则忽略）。 |
| 5 | **注释**您在测试中使用的注释类型。 |
| 6 | **暂停**将用于此测试中找到的所有测试方法的默认超时。 |

在本章中，我们将向您展示一个示例，其中包含两个测试类 Test1 和 Test2，它们可以使用测试套件一起运行。

## 创建一个类

在**/work/testng/src**中创建一个要测试的 java 类，例如**MessageUtil.java**。

 **```
/*
* This class prints the given message on console.
*/

public class MessageUtil {
   private String message;

   // Constructor
   // @param message to be printed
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

在**/work/testng/src中创建一个名为****Test1.java**的 java 类文件。

 **```
import org.testng.Assert;
import org.testng.annotations.Test;

public class Test1 {
   String message = "Manisha";
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testPrintMessage() {
      System.out.println("Inside testPrintMessage()");
      Assert.assertEquals(message, messageUtil.printMessage());
   }
}

```

在**/work/testng/src中创建一个名为****Test2.java**的 java 类文件。

 **```
import org.testng.Assert;
import org.testng.annotations.Test;

public class Test2 {
   String message = "Manisha";
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testSalutationMessage() {
      System.out.println("Inside testSalutationMessage()");
      message = "Hi!" + "Manisha";
      Assert.assertEquals(message,messageUtil.salutationMessage());
   }
}

```

**现在，让我们在/work/testng/src**中编写 testng.xml ，其中包含 <suite> 标签，如下所示 -

```
<?xml version = "1.0" encoding = "UTF-8"?>
<!DOCTYPE suite SYSTEM "http://testng.org/testng-1.0.dtd" >

<suite name = "Suite1">

   <test name = "exampletest1">
      <classes>
         <class name = "Test1" />
      </classes>
   </test>

   <test name = "exampletest2">
      <classes>
         <class name = "Test2" />
      </classes>
   </test>

</suite>

```

Suite1 包括**exampletest1**和**exampletest2**。

使用 javac 编译所有 java 类。

```
/work/testng/src$ javac MessageUtil.java Test1.java Test2.java

```

现在，运行 testng.xml，它将运行提供的测试用例类中定义的测试用例。

```
/work/testng/src$ java org.testng.TestNG testng.xml

```

验证输出。

```
  Manisha
  Inside testSalutationMessage()
  Hi!Manisha

  ===============================================
  Suite1
  Total tests run: 2, Passes: 2, Failures: 0, Skips: 0
  ===============================================

```

您还可以检查*测试输出*文件夹。在*Suite1*文件夹下，您可以看到创建的两个 html 文件，exampletest1.html 和 exampletest2.html，如下所示 -

![套件测试](img/a455338e7eed57b6d4c0cdcd84183fc8.png)

![套件测试](img/16d38d204d8c1baee9591706e76e0c78.png)******