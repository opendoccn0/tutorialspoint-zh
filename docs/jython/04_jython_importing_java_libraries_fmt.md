# Jython - 导入 Java 库

Jython 最重要的功能之一是它能够在 Python 程序中导入 Java 类。我们可以在 Jython 中导入任何 `java` 包或类，就像在 Java 程序中一样。以下示例显示如何在 Python (Jython) 脚本中导入 `java.util` 包以声明 `Date` 类的对象。

`现场演示`：
```python
from java.util import Date
d = Date()
print d
```

将上述代码保存为 `UtilDate.py` 并从命令行运行。将显示当前日期和时间的实例。

```bash
C:\jython27\bin>jython UtilDate.py
Sun Jul 09 00:05:43 IST 2017
```

## Java 库中的常用包

Java 库中的以下包更常被导入到 Jython 程序中，主要是因为标准 Python 库要么没有等效项，要么不那么好。

*   小服务程序
*   联合管理系统
*   J2EE
*   Java文档
*   Swing 被认为优于其他 GUI 工具包

任何与此相关的 Java 包都可以导入到 Jython 脚本中。这里，以下 java 程序存储并编译在名为 `foo` 的包中。

```java
package foo;
public class HelloWorld {
   public void hello() {
      System.out.println("Hello World!");
   }
   public void hello(String name) {
      System.out.printf("Hello %s!", name);
   }
}
```

此 `HelloWorld.class` 导入到以下 Jython 脚本中。可以从 Jython 脚本 `importex.py` 调用此类中的方法。

```python
from foo import HelloWorld
h = HelloWorld()
h.hello()
h.hello("TutorialsPoint")
```

保存并从命令行执行上述脚本以获得以下输出。

```bash
C:\jython27\bin>jython importex.py
Hello World!
Hello TutorialsPoint!
```