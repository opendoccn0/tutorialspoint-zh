# Struts 2 - 环境设置

* * *

我们的第一个任务是运行一个最小的 Struts 2 应用程序。本章将指导您如何准备开发环境以开始使用 Struts 2。

我假设您的计算机上已经安装了 JDK (5+)、Tomcat 和 Eclipse。如果您没有安装这些组件，请按照快速通道上给定的步骤操作 -

## 第 1 步 - 设置 Java 开发工具包 (JDK)

[您可以从 Oracle 的 Java 站点 - Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载最新版本的 SDK 。您将在下载的文件中找到安装 JDK 的说明，按照给定的说明进行安装和配置设置。最后，设置 PATH 和 JAVA_HOME 环境变量以引用包含 java 和 javac 的目录，通常分别为 java_install_dir/bin 和 java_install_dir。

如果您运行的是 Windows 并将 SDK 安装在 C:\jdk1.5.0_20 中，则应在 C:\autoexec.bat 文件中输入以下行。

```
set PATH = C:\jdk1.5.0_20\bin;%PATH%
set JAVA_HOME = C:\jdk1.5.0_20

```

或者，在 Windows NT/2000/XP 上 -

*   您可以右键单击“我的电脑”，选择“属性”，然后选择“高级”，然后选择“环境变量”。然后，您将更新 PATH 值并按“确定”按钮。

*   在 Unix（Solaris、Linux 等）上，如果 SDK 安装在 /usr/local/jdk1.5.0_20 中并且您使用 C shell，则需要将以下内容放入 .cshrc 文件中。

在 Unix（Solaris、Linux 等）上，如果 SDK 安装在 /usr/local/jdk1.5.0_20 中并且您使用 C shell，则需要将以下内容放入 .cshrc 文件中。

```
setenv PATH /usr/local/jdk1.5.0_20/bin:$PATH
setenv JAVA_HOME /usr/local/jdk1.5.0_20

```

或者，如果您使用 Borland JBuilder、Eclipse、IntelliJ IDEA 或 Sun ONE Studio 等集成开发环境 (IDE)，请编译并运行一个简单的程序以确认 IDE 知道您安装 Java 的位置，否则按照给定的IDE文档。

## 第 2 步 - 设置 Apache Tomcat

[您可以从https://tomcat.apache.org/](https://tomcat.apache.org/)下载最新版本的 Tomcat 。下载安装后，将二进制发行版解压到一个方便的位置。

例如，在 Windows 上的 C:\apache-tomcat-6.0.33 中，或在 Linux/Unix 上的 /usr/local/apachetomcat-6.0.33 中，并创建指向这些位置的 CATALINA_HOME 环境变量。

您可以通过在Windows机器上执行以下命令来启动Tomcat，或者您可以简单地双击startup.bat

```
%CATALINA_HOME%\bin\startup.bat

or

C:\apache-tomcat-6.0.33\bin\startup.bat

```

Tomcat 可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 -

```
$CATALINA_HOME/bin/startup.sh

or

/usr/local/apache-tomcat-6.0.33/bin/startup.sh

```

成功启动后，可以通过访问**http://localhost:8080/ 来**使用 Tomcat 附带的默认 Web 应用程序。如果一切正常，那么它应该显示以下结果 -

![雄猫主页](img/e626c427a0aebab2f2f80fac858489a2.png)

有关配置和运行 Tomcat 的更多信息可以在此处包含的文档以及 Tomcat 网站上找到： https: [//tomcat.apache.org/](https://tomcat.apache.org/)

可以通过在 Windows 机器上执行以下命令来停止 Tomcat -

```
%CATALINA_HOME%\bin\shutdown

or

C:\apache-tomcat-5.5.29\bin\shutdown

```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来停止 Tomcat -

```
$CATALINA_HOME/bin/shutdown.sh

or

/usr/local/apache-tomcat-5.5.29/bin/shutdown.sh

```

## 第 3 步 - 设置 Eclipse (IDE)

本教程中的所有示例都是使用 Eclipse IDE 编写的。我建议您在计算机上安装最新版本的 Eclipse。

安装 Eclipse 从[https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/)下载最新的 Eclipse 二进制文件。下载安装后，将二进制发行版解压到一个方便的位置。

例如，在 Windows 上的 C:\eclipse 中，或在 Linux/Unix 上的 /usr/local/eclipse 中，最后适当地设置 PATH 变量。可以通过在 Windows 机器上执行以下命令来启动 Eclipse，也可以直接双击 eclipse.exe

```
%C:\eclipse\eclipse.exe

```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 Eclipse -

```
$/usr/local/eclipse/eclipse

```

成功启动后，如果一切正常，应该显示以下结果 -

![Eclipse 主页](img/df10531ef00386d66531a5db8a9fd9d9.png)

## 第 4 步 - 设置 Struts2 库

现在，如果一切正常，那么您可以继续设置 Struts2 框架。以下是在您的计算机上下载并安装 Struts2 的简单步骤。

*   选择是要在 Windows 还是 Unix 上安装 Struts2，然后继续下一步，下载适用于 Windows 的 .zip 文件和适用于 Unix 的 .tz 文件。

*   [从https://struts.apache.org/download.cgi](https://struts.apache.org/download.cgi)下载最新版本的 Struts2 二进制文件。

*   在编写本教程时，我下载了**struts-2.0.14-all.zip**，当您解压下载的文件时，它将为您提供 C:\struts-2.2.3 内的目录结构，如下所示。

![斯特茨目录](img/79f285c45f61b4dbd529de771407e447.png)

第二步是在任何位置提取 zip 文件，我在Windows 7 计算机上的**c:\**文件夹中下载并提取了**struts-2.2.3-all.zip**，以便将所有 jar 文件放入**C:\struts-2.2 .3\lib**。确保正确设置 CLASSPATH 变量，否则在运行应用程序时会遇到问题。