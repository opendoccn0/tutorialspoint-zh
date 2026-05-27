# Spring Boot - 引导

本章将向您解释如何在 Spring Boot 应用程序上执行引导。

## Spring Initializer

引导 Spring Boot 应用程序的方法之一是使用 `Spring Initializer`。为此，您必须访问 `Spring Initializer` 网页[www.start.spring.io](https://start.spring.io/)并选择您的构建、Spring Boot 版本和平台。此外，您还需要提供组、工件和运行应用程序所需的依赖项。

请观察以下屏幕截图，其中显示了一个示例，其中我们添加了 `spring-boot-starter-web` 依赖项来编写 REST 端点。

![弹簧初始化器](img/c13da8a723f0a371f8f6842ff5b5d3ec.png)

提供组、工件、依赖项、构建项目、平台和版本后，单击 **“生成项目”** 按钮。将下载 zip 文件并解压文件。

本节将向您介绍使用 Maven 和 Gradle 的示例。

## Maven

下载项目后，解压缩文件。现在，您的 `pom.xml` 文件如下所示 -

```
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">

   <modelVersion>4.0.0</modelVersion>
   <groupId>com.tutorialspoint</groupId>
   <artifactId>demo</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <packaging>jar</packaging>

   <name>demo</name>
   <description>Demo project for Spring Boot</description>

   <parent>
      <groupId>org.springframework.boot</groupId>
      <artifactId>spring-boot-starter-parent</artifactId>
      <version>1.5.8.RELEASE</version>
      <relativePath/> <!-- lookup parent from repository -->
   </parent>

   <properties>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
      <project.reporting.outputEncoding>UTF-8</project.reporting.outputEncoding>
      <java.version>1.8</java.version>
   </properties>

   <dependencies>
      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-web</artifactId>
      </dependency>

      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
   </dependencies>

   <build>
      <plugins>
         <plugin>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-maven-plugin</artifactId>
         </plugin>
      </plugins>
   </build>

</project>
```

## Gradle

下载项目后，解压缩文件。现在您的 `build.gradle` 文件如下所示 -

```
buildscript {
   ext {
      springBootVersion = '1.5.8.RELEASE'
   }
   repositories {
      mavenCentral()
   }
   dependencies {
      classpath("org.springframework.boot:spring-boot-gradle-plugin:${springBootVersion}")
   }
}
apply plugin: 'java'
apply plugin: 'eclipse'
apply plugin: 'org.springframework.boot'

group = 'com.tutorialspoint'
version = '0.0.1-SNAPSHOT'
sourceCompatibility = 1.8

repositories {
   mavenCentral()
}
dependencies {
   compile('org.springframework.boot:spring-boot-starter-web')
   testCompile('org.springframework.boot:spring-boot-starter-test')
}
```

## 类路径依赖

Spring Boot 提供了许多 `Starters` 来将 jar 添加到我们的类路径中。例如，为了编写 Rest Endpoint，我们需要在类路径中添加 `spring-boot-starter-web` 依赖项。观察下面显示的代码以更好地理解 -

### Maven 依赖

```
<dependencies>
   <dependency>
      <groupId>org.springframework.boot</groupId>
      <artifactId>spring-boot-starter-web</artifactId>
   </dependency>
</dependencies>
```

### Gradle 依赖

```
dependencies {
   compile('org.springframework.boot:spring-boot-starter-web')
}
```

## 主要方法

主要方法应该是编写 Spring Boot Application 类。此类应使用 `@SpringBootApplication` 进行注释。这是 Spring Boot 应用程序启动的入口点。您可以在默认包的 `src/java/main` 目录下找到主类文件。

在此示例中，主类文件位于 `src/java/main` 目录，默认包为 `com.tutorialspoint.demo`。观察此处显示的代码以更好地理解 -

```
package com.tutorialspoint.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
}
```

## 编写休息端点

要在 Spring Boot 应用程序主类文件本身中编写一个简单的 Hello World Rest 端点，请按照以下步骤操作：

*   首先，在类的顶部添加 `@RestController` 注释。

*   现在，使用 `@RequestMapping` 注释编写一个请求 URI 方法。

*   然后，Request URI 方法应返回 `Hello World` 字符串。

现在，您的主 Spring Boot 应用程序类文件将如下所示：

```
package com.tutorialspoint.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@SpringBootApplication
@RestController

public class DemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
   @RequestMapping(value = "/")
   public String hello() {
      return "Hello World";
   }
}
```

## 创建可执行 JAR

让我们在命令提示符中使用 Maven 和 Gradle 命令创建一个可执行 JAR 文件来运行 Spring Boot 应用程序，如下所示 -

使用 Maven 命令 `mvn clean install` ，如下所示 -

![命令 MVN 全新安装](img/07f330c8e2870a3a30f14f4e146a9c90.png)

执行命令后，您可以在命令提示符处看到 `BUILD SUCCESS` 消息，如下所示 -

![建立成功信息](img/595ee25b44c2268cc2be64aac0af3045.png)

使用 Gradle 命令 `gradle clean build` 如下所示 -

![Gradle 清洁构建](img/c6db65f9f12a0289d367f5a460867107.png)

执行命令后，您可以在命令提示符中看到 `BUILD SUCCESSFUL` 消息，如下所示 -

![命令提示符中的构建成功消息](img/870e1f7b89273b4a16ea0ac0b56080ce.png)

## 使用 Java 运行 Hello World

创建可执行 JAR 文件后，您可以在以下目录下找到它。

对于 Maven，您可以在目标目录下找到 JAR 文件，如下所示 -

![Maven JAR 文件目标目录](img/321a788eceb8e985e3f45a9b828687f7.png)

对于 Gradle，您可以在 `build/libs` 目录下找到 JAR 文件，如下所示 -

![Build Libs 目录下的 JAR 文件](img/23ad5cce3d2b311f6fd9521e12acf581.png)

现在，使用命令 `java –jar <JARFILE>` 运行 JAR 文件。请注意，在上面的示例中，JAR 文件名为 `demo-0.0.1-SNAPSHOT.jar`。

![名为 Demo SNAPSHOT 的 JAR 文件](img/3916b205857549958accb057aab3b8f1.png)

运行 jar 文件后，您可以在控制台窗口中看到输出，如下所示 -

![控制台窗口中的输出](img/de881bc4e2408a1760c4d788a44c7bf8.png)

现在，查看控制台，Tomcat 在端口 8080 (http) 上启动。现在，转到 Web 浏览器并点击 URL `http://localhost:8080/` ，您可以看到如下所示的输出 -

![Tomcat 在端口 8080 (http) 上启动。](img/b993f08e235dc9a590725fafd530b6b0.png)