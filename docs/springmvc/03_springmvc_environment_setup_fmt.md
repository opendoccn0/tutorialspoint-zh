# Spring MVC - 环境设置

本章将指导您如何准备开发环境以开始使用 Spring 框架。它还将教您如何在设置 Spring 框架之前在您的计算机上设置 `JDK`、`Maven` 和 `Eclipse`。

## 设置 Java 开发工具包 (JDK)

您可以从 [Oracle 的 Java 站点 - Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html) 下载最新版本的 `SDK`。您将在下载的文件中找到安装 `JDK` 的说明，按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

如果您运行的是 `Windows` 并已将 `JDK` 安装在 `C:\jdk-11.0.11` 中，则必须将以下行放入 `C:\autoexec.bat` 文件中。

```
set PATH=C:\jdk-11.0.11;%PATH% 
set JAVA_HOME=C:\jdk-11.0.11 
```

或者，在 `Windows NT/2000/XP` 上，您必须右键单击“我的电脑”，选择“属性”→“高级”→“环境变量”。然后，您必须更新 `PATH` 值并单击“确定”按钮。

在 `Unix`（`Solaris`、`Linux` 等）上，如果 `SDK` 安装在 `/usr/local/jdk-11.0.11` 中并且您使用 `C shell`，则必须将以下内容放入 `.cshrc` 文件中。

```
setenv PATH /usr/local/jdk-11.0.11/bin:$PATH 
setenv JAVA_HOME /usr/local/jdk-11.0.11
```

或者，如果您使用集成开发环境 (`IDE`)，如 `Borland JBuilder`、`Eclipse`、`IntelliJ IDEA` 或 `Sun ONE Studio`，则必须编译并运行一个简单的程序来确认 `IDE` 知道您安装了 `Java` 的位置。否则，您将必须按照 `IDE` 文档中的规定进行正确的设置。

## 设置 Eclipse IDE

本教程中的所有示例都是使用 `Eclipse IDE` 编写的。因此，我们建议您应该在计算机上安装最新版本的 `Eclipse`。

要安装 `Eclipse IDE`，请从 [www.eclipse.org/downloads](https://www.eclipse.org/downloads/) 下载最新的 `Eclipse` 二进制文件。下载安装后，将二进制发行版解压到一个方便的位置。例如，在 `Windows` 上的 `C:\eclipse` 中，或在 `Linux/Unix` 上的 `/usr/local/eclipse` 中，最后适当地设置 `PATH` 变量。

`Eclipse` 可以通过在 `Windows` 机器上执行以下命令来启动，或者只需双击 `eclipse.exe`

```
%C:\eclipse\eclipse.exe 
```

可以通过在 `Unix`（`Solaris`、`Linux` 等）机器上执行以下命令来启动 `Eclipse` -

```
$/usr/local/eclipse/eclipse
```

成功启动后，如果一切正常，那么它应该显示以下结果 -

![Eclipse 主页](img/738838bca92c5adcba0e09297e9bf7bb.png)

## 安装 Apache 通用日志记录 API

您可以从 [https://commons.apache.org/logging/](https://commons.apache.org/logging/download_logging.cgi) 下载最新版本的 `Apache Commons Logging API`。下载安装后，将二进制发行版解压到一个方便的位置。

例如 – `Windows` 上的 `C:\commons-logging-1.1.1` 或 `Linux/Unix` 上的 `/usr/local/commons-logging1.1.1`。该目录下会有如下 `jar` 文件以及其他支持文档等。

![通用日志API](img/61cb3921e32255dfbae1efd2549aae05.png)

确保在此目录中正确设置 `CLASSPATH` 变量，否则在运行应用程序时将遇到问题。

## 设置 Spring 框架库

现在，如果一切正常，那么我们可以继续设置 `Spring` 框架。以下是在计算机上下载并安装框架的步骤。

*   选择要在 `Windows` 还是 `UNIX` 上安装 `Spring`，然后继续下一步，下载适用于 `Windows` 的`.zip`文件和适用于 `Unix` 的`.tz`文件。
*   从 [https://repo.spring.io/release/org/springframework/spring](https://repo.spring.io/release/org/springframework/spring) 下载最新版本的 `Spring` 框架二进制文件。
*   我们已经在 `Windows` 机器上下载了 `spring-5.3.14-dist.zip`，当我们解压下载的文件时，它会给出里面的目录结构- `E:\spring`，如下所示。

![春季目录](img/8b3e5ac41bbdbba18c5983a6e314efe5.png)

您将在目录 `E:\spring\libs` 中找到所有 `Spring` 库。确保在此目录中正确设置 `CLASSPATH` 变量；否则，我们在运行应用程序时将会遇到问题。如果我们使用 `Eclipse`，那么就不需要设置 `CLASSPATH`，因为所有的设置都将通过 `Eclipse` 完成。

完成最后一步后，您就可以开始第一个 `Spring` 示例了，您将在下一章中看到它。