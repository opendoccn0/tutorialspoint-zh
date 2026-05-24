# Maven - IntelliJ IDEA IDE 集成

* * *

IntelliJ IDEA 具有对 Maven 的内置支持。在此示例中，我们使用 IntelliJ IDEA Community Edition 11.1。

下面列出了 IntelliJ IDEA 的一些功能 -

*   您可以从 IntelliJ IDEA 运行 Maven 目标。

*   您可以使用 IntelliJ IDEA 自己的控制台查看 Maven 命令的输出。

*   您可以在 IDE 中更新 Maven 依赖项。

*   您可以从 IntelliJ IDEA 中启动 Maven 构建。

*   IntelliJ IDEA 基于 Maven 的 pom.xml 自动进行依赖管理。

*   IntelliJ IDEA 从其工作区解析 Maven 依赖项，而无需安装到本地 Maven 存储库（要求依赖项项目位于同一工作区）。

*   IntelliJ IDEA 会自动从远程 Maven 存储库下载所需的依赖项和源。

*   IntelliJ IDEA 提供了用于创建新 Maven 项目 pom.xml 的向导。

以下示例将帮助您利用集成 IntelliJ IDEA 和 Maven 的优势。

## 在 IntelliJ IDEA 中创建一个新项目

我们将使用新建项目向导导入 Maven 项目。

*   打开 IntelliJ IDEA。

*   选择**“文件”菜单 >“新建项目”**选项。

*   选择从现有模型导入项目。

![IntelliJ IDEA 中的新项目，步骤 1。](img/7858fbd191390c1c6c7498ca5e562dd1.png)

*   选择 Maven 选项

![IntelliJ IDEA 中的新项目，步骤 2。](img/3c0af998dec534651e703497262811b7.png)

*   选择项目位置，即使用 Maven 创建项目的位置。我们创建了一个 Java 项目 ConsumerBanking。转到“创建 Java 项目”一章，了解如何使用 Maven 创建项目。

![IntelliJ IDEA 中的新项目，步骤 3。](img/1541e23a29105187d0007be2d063c007.png)

*   选择要导入的 Maven 项目。

![IntelliJ IDEA 中的新项目，步骤 4。](img/50dec222803e892660b0416ff7b3282f.png)

*   输入项目名称并单击完成。

![IntelliJ IDEA 中的新项目，步骤 5。](img/b47232634ee8f442f0cf347a6f142e48.png)

*   现在，您可以在IntelliJ IDEA中看到maven项目。查看 ConsumerBanking 项目外部库。您可以看到 IntelliJ IDEA 已将 Maven 依赖项添加到 Maven 部分下的构建路径中。

![IntelliJ IDEA 中的 Maven 项目。](img/7b3e46707305500a6017d984350d51f7.png)

## 在IntelliJ IDEA中构建maven项目

现在，是时候使用 IntelliJ IDEA 的功能来构建这个项目了。

*   选择 ConsumerBanking 项目。

*   选择**构建菜单 > 重建项目**选项

您可以在 IntelliJ IDEA 控制台中看到输出

```
4:01:56 PM Compilation completed successfully

```

## 在 IntelliJ IDEA 中运行应用程序

*   选择 ConsumerBanking 项目。

*   右键单击 App.java 打开上下文菜单。

*   选择**运行App.main()**

![IntelliJ IDEA 中的 Maven 项目。](img/b332eb1b7c72318b9e5987ee66ac24c6.png)

您将在 IntelliJ IDEA 控制台中看到结果。

```
"C:\Program Files\Java\jdk1.6.0_21\bin\java"
-Didea.launcher.port=7533 
"-Didea.launcher.bin.path=
C:\Program Files\JetBrains\IntelliJ IDEA Community Edition 11.1.2\bin"
-Dfile.encoding=UTF-8 
-classpath "C:\Program Files\Java\jdk1.6.0_21\jre\lib\charsets.jar;

C:\Program Files\Java\jdk1.6.0_21\jre\lib\deploy.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\javaws.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\jce.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\jsse.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\management-agent.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\plugin.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\resources.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\rt.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\ext\dnsns.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\ext\localedata.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\ext\sunjce_provider.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\ext\sunmscapi.jar;
C:\Program Files\Java\jdk1.6.0_21\jre\lib\ext\sunpkcs11.jar

C:\MVN\consumerBanking\target\classes;
C:\Program Files\JetBrains\
IntelliJ IDEA Community Edition 11.1.2\lib\idea_rt.jar" 
com.intellij.rt.execution.application.AppMain com.companyname.bank.App
Hello World!

Process finished with exit code 0

```