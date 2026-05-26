# Java 14 - 打包工具

Java 14引入了一个新的打包工具，基于`javapackager`的`jpackage`。`javapackager`是在Java 8中引入的，是JavaFX工具包的一部分。由于JavaFX从Java 11版本中分离出来，因此标准产品中不再提供此打包工具。

这个新工具的开发目的是为操作系统提供本机安装程序。例如，用于Windows的`msi`/`exe`、用于MacOS的`pkg`/`dmg`、用于Linux的`deb`/`rpm`等等。如果没有这个工具，开发人员通常会共享一个`jar`文件，用户必须在自己的JVM中运行该文件。

开发人员可以使用`jlink`将所需的JDK模块压缩为最小模块，并使用`jpackage`创建轻量级映像。

## 例子

考虑以下示例 -

*API测试器.java*

```java
public class APITester {
   public static void main(String[] args) {
      System.out.println("Welcome to TutorialsPoint.");
   }
}
```

## 编译并运行程序

```
$javac APITester.java
$jar cf APITester.jar APITester.class
```

## 输出

对于Windows可执行文件，您需要下载[WiX Toolset v3.11.2(wix311-binaries.zip)](https://github.com/wixtoolset/wix3/releases/tag/wix3112rtm)并将工具包添加到您的路径。

创建`jar`并设置路径后，将`jar`放入名为`lib`的文件夹中，并运行以下命令来创建Windows MSI安装程序。

```
$jpackage --input lib --name APITester --main-jar APITester.jar --main-class APITester --type msi --java-options '--enable-preview'
WARNING: Using incubator modules: jdk.incubator.jpackage
```