# SLF4J - 环境设置

***

本章将介绍如何在 `eclipse` IDE 中设置 SLF4J 环境。在继续安装之前，请确保您的系统中已安装 `eclipse`。如果没有，请下载并安装 `eclipse`。

有关 `eclipse` 的更多信息，请参阅我们的 [Eclipse 教程](/eclipse/index.htm)。

## 第 1 步：下载依赖 JAR 文件

打开 SLF4J 网站官方[主页，进入下载页面。](https://www.slf4j.org)

![SLF4J 主页](img/9b3933d55a86a2e82718535f28f1dc76.png)

现在，根据您的操作系统（如果是 Windows `.zip` 文件或 Linux `tar.gz` 文件）下载最新稳定版本的 `slf4j-XX.tar.gz` 或 `slf4j-XX.zip`。

在下载的文件夹中，您将找到 `slf4j-api-XX.jar`。这是所需的 Jar 文件。

## 步骤 2：创建项目并设置构建路径

打开 `eclipse` 并创建一个示例项目。右键单击该项目，选择选项 `“构建路径”→“配置构建路径...”`，如下所示。

![项目并设置构建路径](img/ce53b01adec5d9d01f5ca0cf49719414.png)

在 `“库”` 选项卡的 `“Java 构建路径”` 框架中，单击 `“添加外部 JAR...”`。

![Java 构建路径](img/351782194a4b587c8beb1dbdf6978703.png)

选择下载的 `slf4j-api-XX.jar` 文件，然后单击 `“应用并关闭”`。

![申请并关闭](img/a62da5ced25d83fc38c7876c87d1db71.png)

## SLF4J 绑定

除了 `slf4j-api-XX.jar` 文件之外，SLF4J 还提供了其他几个 Jar 文件，如下所示。这些称为 SLF4J 绑定。

![SLF4J 绑定](img/964cd7a4568a73131664eb89cbef3449.png)

其中每个绑定都适用于其各自的日志记录框架。

下表列出了 SLF4J 绑定及其相应的框架。

| 先生编号 | Jar 文件和日志框架 |
| --- | --- |
| 1 | `slf4j-nop-XX.jar` 不进行任何操作，丢弃所有日志记录。 |
| 2 | `slf4j-simple-XX.jar` 简单的实现，其中打印 info 及更高级别的消息，并将所有输出保留到 `System.err`。 |
| 3 | `slf4j-jcl-XX.jar` Jakarta Commons 日志框架。 |
| 4 | `slf4j-jdk14-XX.jar` Java.util.logging 框架 (7 月)。 |
| 5 | `slf4j-log4j12-XX.jar` Log4J 框架。此外，您需要有 `log4j.jar`。 |

要使 SLF4J 与 `slf4j-api-XX.jar` 一起工作，您需要在项目的类路径（设置构建路径）中添加所需记录器框架的相应 Jar 文件（绑定）。

要从一种框架切换到另一种框架，您需要替换相应的绑定。如果没有找到边界，则默认为无操作模式。

## SLF4J 的 Pom.xml

如果您正在创建 `maven` 项目，请打开 `pom.xml` 并将以下内容粘贴到其中并刷新项目。

```
<project xmlns = "http://maven.apache.org/POM/4.0.0"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0
   http://maven.apache.org/xsd/maven-4.0.0.xsd">

   <modelVersion>4.0.0</modelVersion>
   <groupId>Sample</groupId>
   <artifactId>Sample</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <build>
      <sourceDirectory>src</sourceDirectory>
      <plugins>
         <plugin>
            <artifactId>maven-compiler-plugin</artifactId>
            <version>3.7.0</version>
            <configuration>
               <source>1.8</source>
               <target>1.8</target>
            </configuration>
         </plugin>
      </plugins>
   </build>
   <dependencies>
      <dependency>
         <groupId>org.slf4j</groupId>
         <artifactId>slf4j-api</artifactId>
         <version>1.7.25</version>
      </dependency>
   </dependencies>
</project>
```