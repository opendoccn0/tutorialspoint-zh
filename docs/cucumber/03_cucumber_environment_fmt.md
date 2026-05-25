# Cucumber - 环境

在本章中，我们将看到在 Windows 机器上使用 Selenium WebDriver 和 Java 来设置 Cucumber 的环境。

## 环境设置的先决条件

以下是设置所需的先决条件 -

### 爪哇

**为什么我们需要**- Java 是一种强大的编程语言。Cucumber支持Java平台执行。

**如何安装**-

**步骤 1** - 从以下链接下载 `jdk` 和 `jre` [http://www.oracle.com/technetwork/java/javase/downloads/index.html](http://www.oracle.com/technetwork/java/javase/downloads/index.html)

**步骤 2** - 接受许可协议。

**步骤 3** - 安装 `JDK` 和 `JRE`。

**步骤 4** - 设置环境变量，如以下屏幕截图所示。

![系统属性](img/2396c58cca47029608087ac525b78fbe.png)

![编辑系统变量](img/94bf95c8faa97d55498924787609772f.png)

### 蚀

**为什么我们需要**- `Eclipse` 是一个集成开发环境 (`IDE`)。它包含一个基础工作区和一个用于自定义环境的可扩展插件系统。

**如何安装**-

**步骤 1** - 确保您的计算机上安装了 `JAVA`。

**步骤 2** - 从 [https://eclipse.org/downloads/](https://eclipse.org/downloads/) 下载 `Eclipse`

**步骤 3** - 解压并安装 `Eclipse`。

### 梅文

**为什么我们需要**- `Maven` 是一个主要用于 `Java` 项目的构建自动化工具。它提供了一个通用平台来执行生成源代码、编译代码、将代码打包到 `jar` 等活动。以后如果任何软件版本发生更改，`Maven` 提供了一种简单的方法来相应地修改测试项目。

**如何安装**-

**步骤 1** - 从以下链接下载 `Maven` - [https://maven.apache.org/download.cgi](https://maven.apache.org/download.cgi)

**步骤 2** - 解压缩文件并记住位置。

**步骤 3** - 创建环境变量 `MAVEN_HOME`，如以下屏幕截图所示。

![系统变量](img/4706833bed0a3877486d90d1cf5b1da3.png)

**步骤 4** - 编辑 `Path` 变量并包含 `Maven`，如以下屏幕截图所示。

![编辑路径变量](img/27f38e362f40265ea2d754e13c307d1a.png)

**步骤 5** - 从 `Eclipse` 下载 `MAVEN` 插件。

**步骤 6** - 打开 `Eclipse`。

**步骤 7** - 转到 `帮助` → `Eclipse Marketplace` → 搜索 `Maven` → `Maven Integration for Eclipse` → `安装`。

## 使用 Maven 配置 Cucumber

**步骤 1** - 创建一个 `Maven` 项目。

*   转到 `文件` → `新建` → `其他` → `Maven` → `Maven 项目` → `下一步`。
*   提供组 `ID`（组 `ID` 将在所有项目中唯一标识您的项目）。
*   提供 `artifact Id`（`artifact Id`是不带版本的`jar`的名称。您可以选择任何名称，小写）。单击“完成”。

![新的 Maven 项目](img/44373afb87c3c18e1bc426e9a8ab4533.png)

**步骤 2** - 打开 `pom.xml`。

*   转到 `Eclipse` 左侧的包资源管理器。
*   展开项目 `CucumberTest`。
*   找到 `pom.xml` 文件。
*   右键单击并选择选项，使用“文本编辑器”打开。

**步骤 3** - 添加 `selenium` 的依赖关系：这将指示 `Maven` 要将哪些 `Selenium jar` 文件从中央存储库下载到本地存储库。

*   在编辑模式下打开 `pom.xml`，在 `project` 标签内创建依赖项标签（`<dependency></dependency>`）。
*   在依赖项标记内，创建依赖项标记 (`<dependency></dependency>`)。
*   在依赖项标记中提供以下信息。

```xml
<dependency> 
   <groupId>org.seleniumhq.selenium</groupId> 
   <artifactId>selenium-java</artifactId> 
   <version>2.47.1</version> 
</dependency>
```

**步骤 4** - 添加 `Cucumber-Java` 的依赖项：这将指示 `Maven`，哪些 `Cucumber` 文件将从中央存储库下载到本地存储库。

*   再创建一个依赖标记。
*   在依赖标签中提供以下信息

```xml
<dependency> 
   <groupId>info.cukes</groupId> 
   <artifactId>cucumber-java</artifactId> 
   <version>1.0.2</version> 
   <scope>test</scope> 
</dependency>
```

**步骤 5** - 添加 `Cucumber-JUnit` 的依赖项：这将指示 `Maven`，哪些 `Cucumber JUnit` 文件将从中央存储库下载到本地存储库。

*   再创建一个依赖标记。
*   在依赖标签中提供以下信息

```xml
<dependency> 
   <groupId>info.cukes</groupId> 
   <artifactId>cucumber-junit</artifactId> 
   <version>1.0.2</version> 
   <scope>test</scope> 
</dependency>
```

**步骤 6** - 添加 `JUnit` 的依赖项：这将指示 `Maven`，哪些 `JUnit` 文件将从中央存储库下载到本地存储库。

*   再创建一个依赖标记。
*   在依赖项标记中提供以下信息。

```xml
<dependency> 
   <groupId>junit</groupId> 
   <artifactId>junit</artifactId> 
   <version>4.10</version> 
   <scope>test</scope> 
</dependency>
```

**步骤 7** - 验证二进制文件。

*   `pom.xml` 编辑成功后，保存。
*   转到 `项目` → `清理` - 这将需要几分钟的时间。

您将能够看到 `Maven` 存储库，如以下屏幕截图所示。

![包浏览器](img/d26349c29198c619edb6ea00252fae0f.png)

*   创建一个功能文件（稍后介绍）。
*   创建一个步骤定义文件（稍后介绍）。
*   创建一个 `JUnit` 运行程序来运行测试（稍后介绍）。