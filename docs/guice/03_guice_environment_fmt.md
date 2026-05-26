# Google Guice - 环境设置

## 本地环境设置

如果您仍然愿意为 Java 编程语言设置环境，那么本节将指导您如何在计算机上下载和设置 Java。请按照以下步骤设置环境。

Java SE 可以通过[下载 Java](https://www.oracle.com/java/technologies/javase-downloads.html)链接免费获得。因此，您可以根据您的操作系统下载一个版本。

按照说明下载 java 并运行 `.exe` 以在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向正确的安装目录：

### 设置 Windows 2000/XP 的路径

假设您已将 Java 安装在 `c:\Program Files\java\jdk` 目录中：

*   右键单击“我的电脑”并选择“属性”。
*   单击“高级”选项卡下的“环境变量”按钮。
*   现在，更改 `Path` 变量，使其也包含 Java 可执行文件的路径。例如，如果路径当前设置为 `C:\WINDOWS\SYSTEM32`，则将路径更改为 `C:\WINDOWS\SYSTEM32;c:\Program Files\java\jdk\bin`。

### 设置 Windows 95/98/ME 的路径

假设您已将 Java 安装在 `c:\Program Files\java\jdk` 目录中：

*   编辑 `C:\autoexec.bat` 文件并在末尾添加以下行：
    `SET PATH=%PATH%;C:\Program Files\java\jdk\bin`

### 设置 Linux、UNIX、Solaris、FreeBSD 的路径

应将环境变量 `PATH` 设置为指向 Java 二进制文件的安装位置。如果您在执行此操作时遇到问题，请参阅您的 shell 文档。

例如，如果您使用 `bash` 作为 shell，那么您可以将以下行添加到 `.bashrc` 的末尾：
`export PATH=/path/to/java:$PATH`

### 流行的 Java 编辑器

要编写 Java 程序，您需要一个文本编辑器。市场上还有更复杂的 IDE。但目前，您可以考虑以下其中一项：

*   **记事本：** 在 Windows 计算机上，您可以使用任何简单的文本编辑器，例如记事本（本教程推荐）、TextPad。
*   **Netbeans：** 是一个开源且免费的 Java IDE，可以从 [https://www.netbeans.org/index.html](https://www.netbeans.org/index.html) 下载。
*   **Eclipse：** 也是由 eclipse 开源社区开发的 Java IDE，可以从 [https://www.eclipse.org/](https://www.eclipse.org/) 下载。

## 谷歌 Guice 环境

下载最新版本的 Google Guice 和相关 jar 文件。

*   [谷歌 Guice 5.0.0-BETA-1](https://mvnrepository.com/artifact/com.google.inject/guice/5.0.0-BETA-1)
*   [AOP联盟1.0](https://mvnrepository.com/artifact/aopalliance/aopalliance/1.0)
*   [番石榴16.0.1](https://mvnrepository.com/artifact/com.google.guava/guava/30.0-jre)
*   [javax.注入 1.0](https://mvnrepository.com/artifact/javax.inject/javax.inject/1)
*   [汇编9.0](https://mvnrepository.com/artifact/org.ow2.asm/asm/9.0)

在编写本教程时，我们已将它们复制到 `C:\>Google` 文件夹中。

| 操作系统 | 档案名称 |
| --- | --- |
| Windows | `guice-5.0.0-BETA-1.jar;aopalliance-1.0.jar;guava-30.0-jre.jar;javax.inject-1.jar;asm-9.0.jar` |
| Linux | `guice-5.0.0-BETA-1.jar;aopalliance-1.0.jar;guava-30.0-jre.jar;javax.inject-1.jar;asm-9.0.jar` |
| 苹果 | `guice-5.0.0-BETA-1.jar;aopalliance-1.0.jar;guava-30.0-jre.jar;javax.inject-1.jar;asm-9.0.jar` |

### 设置 CLASSPATH 变量

设置 `CLASSPATH` 环境变量以指向 Guice jar 位置。假设您已将 Guice 和相关 jar 存储在各种操作系统上的 Google 文件夹中，如下所示。

| 操作系统 | 输出 |
| --- | --- |
| Windows | 设置环境变量 `CLASSPATH` 为 `%CLASSPATH%;C:\Google\guice-5.0.0-BETA-1.jar;C:\Google\aopalliance-1.0.jar;C:\Google\asm-9.0.jar;C:\Google\guava-30.0-jre.jar;C:\Google\javax.inject-1.jar;.;` |
| Linux | `export CLASSPATH=$CLASSPATH:Google/guice-5.0.0-BETA-1.jar:Google/aopalliance-1.0.jar:C:\Google\asm-9.0.jar:Google/guava-30.0-jre.jar:Google/javax.inject-1.jar:.` |
| 苹果 | `export CLASSPATH=$CLASSPATH:Google/guice-5.0.0-BETA-1.jar:Google/aopalliance-1.0.jar:C:\Google\asm-9.0.jar:Google/guava-30.0-jre.jar:Google/javax.inject-1.jar:.` |