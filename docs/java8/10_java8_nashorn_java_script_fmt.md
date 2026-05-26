# Java 8 - Nashorn JavaScript

Java 8 Nashorn 引入了一个经过大幅改进的 JavaScript 引擎，以取代现有的 Rhino。Nashorn 的性能提高了 2 到 10 倍，因为它直接在内存中编译代码并将字节码传递给 JVM。Nashorn 使用 Java 7 中引入的动态调用功能来提高性能。

## jjs

对于 Nashorn 引擎，JAVA 8 引入了一个新的命令行工具`jjs`，用于在控制台执行 javascript 代码。

### 解释js文件

创建文件`example.js`并将其保存在 `c:\> JAVA` 文件夹中。

### example.js

```javascript
print('Hello World!');
```

打开控制台并使用以下命令。

```
C:\JAVA>jjs sample.js
```

它将产生以下输出：

```
Hello World!
```

### jjs 交互模式

打开控制台并使用以下命令。

```
C:\JAVA>jjs
jjs> print("Hello, World!")
Hello, World!
jjs> quit()
>>
```

### 传递参数

打开控制台并使用以下命令。

```
C:\JAVA> jjs -- a b c
jjs> print('letters: ' +arguments.join(", "))
letters: a, b, c
jjs>
```

## 从 Java 调用 JavaScript

使用`ScriptEngineManager`，可以用Java调用和解释JavaScript代码。

### 例子

使用您选择的任何编辑器（例如 `C:\> JAVA`）创建以下 Java 程序。

### Java8Tester.java

[现场演示](http://tpcg.io/9wGcC5)

```java
import javax.script.ScriptEngineManager;
import javax.script.ScriptEngine;
import javax.script.ScriptException;

public class Java8Tester {

   public static void main(String args[]) {
      ScriptEngineManager scriptEngineManager = new ScriptEngineManager();
      ScriptEngine nashorn = scriptEngineManager.getEngineByName("nashorn");

      String name = "Mahesh";
      Integer result = null;

      try {
         nashorn.eval("print('" + name + "')");
         result = (Integer) nashorn.eval("10 + 2");

      } catch(ScriptException e) {
         System.out.println("Error executing script: "+ e.getMessage());
      }
      System.out.println(result.toString());
   }
}
```

### 验证结果

使用`javac`编译器编译该类，如下所示：

```
C:\JAVA>javac Java8Tester.java
```

现在运行 `Java8Tester`，如下所示：

```
C:\JAVA>java Java8Tester
```

它应该产生以下结果：

```
Mahesh
```

## 从 JavaScript 调用 Java

以下示例说明了如何在 java 脚本中导入和使用 Java 类。

创建`Sample.js`并将其保存在 `c:\> JAVA` 文件夹中。

### Sample.js

```javascript
var BigDecimal = Java.type('java.math.BigDecimal');

function calculate(amount, percentage) {

   var result = new BigDecimal(amount).multiply(new BigDecimal(percentage)).divide(
      new BigDecimal("100"), 2, BigDecimal.ROUND_HALF_EVEN);

   return result.toPlainString();
}
var result = calculate(568000000000000000023,13.9);
print(result);
```

打开控制台并使用以下命令。

```
C:\JAVA>jjs sample.js
```

它应该产生以下输出：

```
78952000000000000003.20
```