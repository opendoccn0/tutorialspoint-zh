# Servlet - 环境设置

---

开发环境是您开发 Servlet、测试它们并最终运行它们的地方。

与任何其他 Java 程序一样，您需要使用 Java 编译器`javac`编译 servlet，编译 servlet 应用程序后，它将部署在配置好的环境中进行测试和运行。

此开发环境设置涉及以下步骤 -

## 设置Java开发工具包

此步骤涉及下载 Java 软件开发工具包 (SDK) 的实现并适当设置 `PATH` 环境变量。

您可以从 Oracle 的 Java 站点 - [Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载 SDK 。

下载 Java 实现后，请按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

如果您运行的是 Windows 并将 SDK 安装在`C:\jdk1.8.0_65`中，则应将以下行放入`C:\autoexec.bat`文件中。

```
set PATH = C:\jdk1.8.0_65\bin;%PATH% 
set JAVA_HOME = C:\jdk1.8.0_65
```

或者，在 Windows NT/2000/XP 上，您也可以右键单击“我的电脑”，选择“属性”，然后选择“高级”，然后选择“环境变量”。然后，您将更新 `PATH` 值并按“确定”按钮。

在 Unix（Solaris、Linux 等）上，如果 SDK 安装在`/usr/local/jdk1.8.0_65`中并且您使用 C shell，则需要将以下内容放入`.cshrc`文件中。

```
setenv PATH /usr/local/jdk1.8.0_65/bin:$PATH 
setenv JAVA_HOME /usr/local/jdk1.8.0_65
```

或者，如果您使用 Borland JBuilder、Eclipse、IntelliJ IDEA 或 Sun ONE Studio 等集成开发环境 (IDE)，请编译并运行一个简单的程序以确认 IDE 知道您安装 Java 的位置。

## 设置 Web 服务器 - Tomcat

市场上有许多支持 servlet 的 Web 服务器。一些 Web 服务器可以免费下载，Tomcat 就是其中之一。

Apache Tomcat 是 Java Servlet 和 Java Server Pages 技术的开源软件实现，可以充当测试 servlet 的独立服务器，并且可以与 Apache Web 服务器集成。以下是在您的计算机上设置 Tomcat 的步骤 -

*   从[https://tomcat.apache.org/](https://tomcat.apache.org/)下载最新版本的 Tomcat 。

*   下载安装后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上的`C:\apache-tomcat-8.0.28`中，或在 Linux/Unix 上的`/usr/local/apache-tomcat-8.0.289`中，并创建指向这些位置的 `CATALINA_HOME` 环境变量。

Tomcat 可以通过在 Windows 机器上执行以下命令来启动 -

```
%CATALINA_HOME%\bin\startup.bat
or
C:\apache-tomcat-8.0.28\bin\startup.bat
```

Tomcat 可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 -

```
$CATALINA_HOME/bin/startup.sh
or
/usr/local/apache-tomcat-8.0.28/bin/startup.sh
```

启动后，可以通过访问`http://localhost:8080/`来使用 Tomcat 附带的默认 Web 应用程序。如果一切正常那么它应该显示以下结果 -

![雄猫主页](img/e6c87ad5f19a11748ad7a1cb0663d15c.png)

有关配置和运行 Tomcat 的更多信息可以在此处包含的文档以及 Tomcat 网站上找到 - [http://tomcat.apache.org](http://tomcat.apache.org)

可以通过在 Windows 机器上执行以下命令来停止 Tomcat -

```
C:\apache-tomcat-8.0.28\bin\shutdown
```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来停止 Tomcat -

```
/usr/local/apache-tomcat-8.0.28/bin/shutdown.sh
```

## 设置 CLASSPATH

由于 servlet 不是 Java Platform, Standard Edition 的一部分，因此您必须向编译器标识 servlet 类。

如果您运行的是 Windows，则需要将以下行放入`C:\autoexec.bat`文件中。

```
set CATALINA = C:\apache-tomcat-8.0.28 
set CLASSPATH = %CATALINA%\common\lib\servlet-api.jar;%CLASSPATH%
```

或者，在 Windows NT/2000/XP 上，您可以转到“我的电脑”->“属性”->“高级”->“环境变量”。然后，您将更新 `CLASSPATH` 值并按“确定”按钮。

在 Unix（Solaris、Linux 等）上，如果您使用 C shell，则应将以下几行放入`.cshrc`文件中。

```
setenv CATALINA = /usr/local/apache-tomcat-8.0.28
setenv CLASSPATH $CATALINA/common/lib/servlet-api.jar:$CLASSPATH
```

**注意** - 假设您的开发目录是`C:\ServletDevel` (Windows) 或`/usr/ServletDevel` (Unix)，那么您需要以与上面添加类似的方式将这些目录添加到 `CLASSPATH` 中。