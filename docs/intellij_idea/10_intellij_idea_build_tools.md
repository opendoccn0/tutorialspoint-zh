# Intellij Idea - 构建工具

* * *

IntelliJ 提供了一种构建和打包 Java 包的方法。它支持 Maven 和 Gradle 等外部构建工具。本章讨论这些构建工具。

## 创建 Maven 项目

按照以下步骤创建 Maven 项目 -

*   导航到**文件 → 项目**。

*   选择 Maven 选项并单击“下一步”按钮。

![Maven项目](img/a942abb45ee84fc648f0028cc8a9fa8f.png)

*   在新项目窗口中，输入**tutorialspoint.com**作为GroupId，输入**HelloWorld**作为ArtifactId。

*   在“新建”窗口中，它将打开 pom.xml 文件。

*   我们需要向该文件添加属性；最终的 pom.xml 文件应如下所示 -

```
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0  
      http://maven.apache.org/xsd/maven-4.0.0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>com.tutorialspoing</groupId>
   <artifactId>HelloWorld</artifactId>
   <version>1.0-SNAPSHOT</version>
   <properties>
      <maven.compiler.source>1.7</maven.compiler.source>
      <maven.compiler.target>1.7</maven.compiler.target>
   </properties>
</project>

```

现在，让我们在Maven 项目的**src/main/java**目录中创建一个 Java 类。按照以下步骤创建类 -

*   导航到 src/main/java 目录。

*   右键单击它并选择**New → Java Class**。

按照以下步骤使用 Maven 编译此类 -

*   导航至运行 → 编辑配置。

*   单击绿色加号图标，然后从下拉菜单中选择 Maven 选项。

*   输入项目名称 Maven-Package。

*   提供包作为命令行。

*   单击“确定”按钮。

![命令行](img/fea8ffb05c93ef30cfa157d97b3a3655.png)

*   导航到“运行”并选择**“Maven-Package”**选项。

*   它将开始构建包。成功构建包后，您将看到以下结果 -

![建筑套件](img/5c433b18d428a9fbdf0a0d5ede35bab0.png)

## 创建 Gradle 项目

在本节中，我们将学习如何创建 Gradle 项目 -

*   导航到**文件 → 项目**并选择 Gradle。

*   单击“下一步”按钮。

*   在新项目窗口中，输入**tutorialspoint**作为GroupId，输入**HelloWorld** 作为ArtifactId。

*   单击“下一步”按钮，验证项目详细信息，然后单击“完成”按钮。

*   按照屏幕上的说明完成该过程。

![完成按钮](img/13d479e4619e88636680b335e55d0b83.png)

*   打开**buildl.gradle**文件并编写Hello任务，如上面的屏幕截图所示。

*   要编译此任务，请导航至**Run → Build-Gradle**选项。