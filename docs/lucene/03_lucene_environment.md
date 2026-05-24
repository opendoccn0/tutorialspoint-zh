# Lucene - 环境设置

* * *

本教程将指导您如何准备开发环境以开始使用 Spring 框架。本教程还将教您如何在设置 Spring 框架之前在计算机上设置 JDK、Tomcat 和 Eclipse -

## 第 1 步 - Java 开发工具包 (JDK) 设置

您可以从 Oracle 的 Java 站点下载最新版本的 SDK：[Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)。您将在下载的文件中找到安装 JDK 的说明；按照给定的说明安装和配置设置。最后设置 PATH 和 JAVA_HOME 环境变量以引用包含 Java 和 javac 的目录，通常分别为 java_install_dir/bin 和 java_install_dir。

如果您运行的是 Windows 并将 JDK 安装在 C:\jdk1.6.0_15 中，则必须将以下行放入 C:\autoexec.bat 文件中。

```
set PATH = C:\jdk1.6.0_15\bin;%PATH%
set JAVA_HOME = C:\jdk1.6.0_15

```

或者，在 Windows NT/2000/XP 上，您也可以右键单击“**我的电脑”**，选择**“属性”**，然后选择**“高级”**，然后选择**“环境变量”**。然后，您将更新**PATH**值并按**“确定”**按钮。

在 Unix（Solaris、Linux 等）上，如果 SDK 安装在 /usr/local/jdk1.6.0_15 中并且您使用 C shell，则需要将以下内容放入 .cshrc 文件中。

```
setenv PATH /usr/local/jdk1.6.0_15/bin:$PATH
setenv JAVA_HOME /usr/local/jdk1.6.0_15

```

或者，如果您使用Borland JBuilder、Eclipse、IntelliJ IDEA 或 Sun ONE Studio 等集成开发环境 (IDE)，请编译并运行一个简单的程序以确认 IDE 知道您安装 Java 的位置，否则请按照中给出的正确**设置**IDE 的文档。

## 第 2 步 - Eclipse IDE 设置

本教程中的所有示例都是使用**Eclipse IDE**编写的。所以我建议你应该在你的机器上安装最新版本的 Eclipse。

[要安装 Eclipse IDE，请从https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/)下载最新的 Eclipse 二进制文件。下载安装后，将二进制发行版解压到一个方便的位置。例如，在**Windows 上的 C:\eclipse 中，**或**在 Linux/Unix 上的 /usr/local/eclipse 中，**最后适当地设置 PATH 变量。

可以通过在 Windows 机器上执行以下命令来启动 Eclipse，也可以直接双击**eclipse.exe**

```
 %C:\eclipse\eclipse.exe

```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 Eclipse -

```
$/usr/local/eclipse/eclipse

```

成功启动后，应该显示以下结果 -

![Eclipse 主页](img/298b2c7ce3c852d95b0c7d1c1e98ad78.png)

## 第 3 步 - 设置 Lucene 框架库

如果启动成功，那么您可以继续设置 Lucene 框架。以下是在您的计算机上下载并安装框架的简单步骤。

[https://archive.apache.org/dist/lucene/java/3.6.2/](https://archive.apache.org/dist/lucene/java/3.6.2/)

*   选择是要在 Windows 还是 Unix 上安装 Lucene，然后继续下一步，下载适用于 Windows 的 .zip 文件和适用于 Unix 的 .tz 文件。

*   [从https://archive.apache.org/dist/lucene/java/](https://archive.apache.org/dist/lucene/java/)下载合适版本的 Lucene 框架二进制文件。

*   在编写本教程时，我在 Windows 计算机上下载了 lucene-3.6.2.zip，当您解压下载的文件时，它将为您提供 C:\lucene-3.6.2 内的目录结构，如下所示。

![Lucene 目录](img/99d8da0034e5d450c3af7d9c6984731c.png)

**您将在目录C:\lucene-3.6.2**中找到所有 Lucene 库。确保在此目录上正确设置 CLASSPATH 变量，否则，您在运行应用程序时将遇到问题。如果您使用Eclipse，则不需要设置CLASSPATH，因为所有设置都将通过Eclipse完成。

完成最后一步后，您就可以继续进行第一个 Lucene 示例了，您将在下一章中看到该示例。