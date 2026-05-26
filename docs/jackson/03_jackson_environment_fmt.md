# Jackson - 环境设置

您确实不需要设置自己的环境来开始学习 Guava（一个基于 JAVA 的库）。原因很简单，我们已经在线设置了Java编程环境，以便您在进行理论工作的同时可以在线编译和执行所有可用的示例。这使您对所阅读的内容充满信心，并使用不同的选项检查结果。请随意修改任何示例并在线执行。

使用以下示例代码框右上角的`Try it`选项尝试以下示例：

```
公共类 MyFirstJavaProgram {

    公共静态无效主（字符串[]args）{
       System.out.println("你好世界");
    }
}
```

对于本教程中给出的大多数示例，您都会找到`尝试`选项，因此只需使用它并享受学习的乐趣。

## 本地环境设置

如果您仍然愿意为 Java 编程语言设置环境，那么本节将指导您如何在计算机上下载和设置 Java。请按照以下步骤设置环境。

[Java SE 可以通过下载 Java](http://java.sun.com/javase/downloads/index_jdk5.jsp)链接免费获得。因此，您可以根据您的操作系统下载一个版本。

按照说明下载 java 并运行 `.exe` 以在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向正确的安装目录：

## 设置 Windows 2000/XP 的路径：

假设您已将 Java 安装在`c:\Program Files\java\jdk`目录中：

*   右键单击“我的电脑”并选择“属性”。
*   单击“高级”选项卡下的“环境变量”按钮。
*   现在，更改“Path”变量，使其也包含 Java 可执行文件的路径。例如，如果路径当前设置为“C:\WINDOWS\SYSTEM32”，则将路径更改为“C:\WINDOWS\SYSTEM32;c:\Program Files\java\jdk\bin”。

## 设置 Windows 95/98/ME 的路径：

假设您已将 Java 安装在`c:\Program Files\java\jdk`目录中：

*   编辑“C:\autoexec.bat”文件并在末尾添加以下行：
    “SET PATH=%PATH%;C:\Program Files\java\jdk\bin”

## 设置 Linux、UNIX、Solaris、FreeBSD 的路径：

应将环境变量 `PATH` 设置为指向 Java 二进制文件的安装位置。如果您在执行此操作时遇到问题，请参阅您的 shell 文档。

例如，如果您使用`bash`作为 shell，那么您可以将以下行添加到 `.bashrc` 的末尾：`export PATH=/path/to/java:$PATH`

## 流行的 Java 编辑器：

要编写 Java 程序，您需要一个文本编辑器。市场上还有更复杂的 IDE。但目前，您可以考虑以下其中一项：

*   **记事本：**在 Windows 计算机上，您可以使用任何简单的文本编辑器，例如记事本（本教程推荐）、TextPad。
*   **Netbeans：**是一个开源且免费的 Java IDE，可以从[http://www.netbeans.org/index.html](http://www.netbeans.org/index.html)下载。
*   **Eclipse：**也是由eclipse开源社区开发的Java IDE，可以从[http://www.eclipse.org/](http://www.eclipse.org/)下载。

## 下载Jackson档案

[从Maven Repository - Jackson](https://mvnrepository.com/artifact/com.fasterxml.jackson.core)下载最新版本的 Jackson jar 文件。在本教程中，下载 `jackson-core-2.8.9.jar`、`jackson-annotations-2.8.9.jar` 和 `jackson-databind-2.8.9.jar` 并将其复制到 `C:\> jackson` 文件夹中。

| 操作系统 | 档案名称 |
| --- | --- |
| Windows | `Jackson-xxx-2.8.9.jar` |
| Linux | `Jackson-xxx-2.8.9.jar` |
| 苹果 | `Jackson-xxx-2.8.9.jar` |

## 设置Jackson环境

设置`jackson_HOME`环境变量以指向计算机上存储 Guava jar 的基本目录位置。假设我们在各种操作系统上的 jackson 文件夹中提取了 `jackson-core-2.8.9.jar`、`jackson-annotations-2.8.9.jar` 和 `jackson-databind-2.8.9.jar`，如下所示。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将环境变量 `jackson_HOME` 设置为 `C:\jackson` |
| Linux | `export jackson_HOME=/usr/local/jackson` |
| 苹果 | `export jackson_HOME=/库/jackson` |

## 设置 CLASSPATH 变量

设置`CLASSPATH`环境变量以指向 jackson jar 位置。假设我们在各种操作系统上将 `jackson-core-2.8.9.jar`、`jackson-annotations-2.8.9.jar` 和 `jackson-databind-2.8.9.jar` 存储在 jackson 文件夹中，如下所示。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将环境变量 `CLASSPATH` 设置为 `%CLASSPATH%;%jackson_HOME%\jackson-core-2.8.9.jar;%jackson_HOME%\jackson-databind-2.8.9.jar;%jackson_HOME%\jackson-annotations-2.8.9.jar;.;` |
| Linux | `export CLASSPATH=$CLASSPATH:$jackson_HOME/jackson-core-2.8.9.jar:$jackson_HOME/jackson-databind-2.8.9.jar:$jackson_HOME/jackson-annotations-2.8.9.jar:.` |
| 苹果 | `export CLASSPATH=$CLASSPATH:$jackson_HOME/jackson-core-2.8.9.jar:$jackson_HOME/jackson-databind-2.8.9.jar:$jackson_HOME/jackson-annotations-2.8.9.jar:.` |