# Spring Boot - Tomcat 部署

通过使用 Spring Boot 应用程序，我们可以创建一个 war 文件来部署到 Web 服务器中。在本章中，您将学习如何创建 WAR 文件并在 Tomcat Web 服务器中部署 Spring Boot 应用程序。

## Spring Boot Servlet 初始化器

传统的部署方式是让 Spring Boot Application `@SpringBootApplication` 类扩展 `SpringBootServletInitializer` 类。Spring Boot Servlet Initializer 类文件允许您在使用 Servlet 容器启动应用程序时对其进行配置。

用于 JAR 文件部署的 Spring Boot 应用程序类文件的代码如下：

```java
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

我们需要扩展 `SpringBootServletInitializer` 类来支持 WAR 文件部署。Spring Boot 应用程序类文件的代码如下：

```java
package com.tutorialspoint.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.web.servlet.support.SpringBootServletInitializer;

@SpringBootApplication
public class DemoApplication extends SpringBootServletInitializer {
   @Override
   protected SpringApplicationBuilder configure(SpringApplicationBuilder application) {
      return application.sources(DemoApplication.class);
   }
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
}
```

## 设置主类

在 Spring Boot 中，我们需要提及应该在构建文件中启动的主类。为此，您可以使用以下代码片段。

### Maven

在 `pom.xml` 属性中添加启动类，如下所示：

```xml
<start-class>com.tutorialspoint.demo.DemoApplication</start-class>
```

### Gradle

在 `build.gradle` 中添加主类名称，如下所示：

```groovy
mainClassName="com.tutorialspoint.demo.DemoApplication"
```

## 将打包JAR更新为WAR

我们必须使用以下代码片段将打包 JAR 更新为 WAR。

### Maven

在 `pom.xml` 中将打包添加为 WAR，如下所示：

```xml
<packaging>war</packaging>
```

### Gradle

在 `build.gradle` 中添加应用程序插件和 war 插件，如下所示：

```groovy
apply plugin: ‘war’
apply plugin: ‘application’
```

现在，让我们编写一个简单的 Rest 端点来返回字符串“Hello World from Tomcat”。要编写 Rest Endpoint，我们需要将 Spring Boot Web starter 依赖项添加到构建文件中。

对于 Maven，使用如下所示的代码在 `pom.xml` 中添加 Spring Boot 启动器依赖项：

```xml
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-web</artifactId>
</dependency>
```

对于 Gradle，使用如下所示的代码在 `build.gradle` 中添加 Spring Boot 启动器依赖项：

```groovy
dependencies {
   compile('org.springframework.boot:spring-boot-starter-web')
}
```

现在，使用如下所示的代码在 Spring Boot 应用程序类文件中编写一个简单的 Rest Endpoint：

```java
package com.tutorialspoint.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.web.servlet.support.SpringBootServletInitializer;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@SpringBootApplication
@RestController
public class DemoApplication extends SpringBootServletInitializer {
   @Override
   protected SpringApplicationBuilder configure(SpringApplicationBuilder application) {
      return application.sources(DemoApplication.class);
   }
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }

   @RequestMapping(value = "/")
   public String hello() {
      return "Hello World from Tomcat";
   }
}
```

## 打包您的应用程序

现在，使用 Maven 和 Gradle 命令创建一个 WAR 文件以部署到 Tomcat 服务器中，以打包您的应用程序，如下所示：

对于 Maven，请使用命令 `mvn package` 来打包应用程序。然后，将创建 WAR 文件，您可以在目标目录中找到它，如下面的屏幕截图所示：

![Maven MVN 包](img/1b0ccd71240cbc965de02595feab94d2.png)

![Maven打包应用程序目标目录](img/4295c66a4d1adf51099026bea2ae6482.png)

对于 Gradle，使用命令 `gradle clean build` 来打包您的应用程序。然后，您的 WAR 文件将被创建，您可以在 `build/libs` 目录下找到它。观察此处给出的屏幕截图以更好地理解：

![Gradle 清理构建命令](img/4252257743e580314befd2fde0816a84.png)

![Maven打包应用程序目标目录](img/4295c66a4d1adf51099026bea2ae6482.png)

## 部署到 Tomcat

现在，运行 Tomcat 服务器，并将 WAR 文件部署到 `webapps` 目录下。观察此处显示的屏幕截图以更好地理解：

![Tomcat Web 应用程序管理器](img/06536d9e50112c122ec269b8923aada7.png)

![网络应用程序目录](img/cee78979b34c3b0b2d6b7b20505da3d7.png)

成功部署后，在 Web 浏览器中点击 URL `http://localhost:8080/demo-0.0.1-SNAPSHOT/` 并观察输出将如下面的屏幕截图所示：

![成功部署屏幕截图](img/bb5ae65a43e1f1ceb8345cd345b4aee8.png)

下面给出了用于此目的的完整代码。

### pom.xml

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"

xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
<modelVersion>4.0.0</modelVersion>

   <groupId>com.tutorialspoint</groupId>
   <artifactId>demo</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <packaging>war</packaging>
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
      <start-class>com.tutorialspoint.demo.DemoApplication</start-class>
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

### build.gradle

```groovy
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
apply plugin: 'war'
apply plugin: 'application'

group = 'com.tutorialspoint'
version = '0.0.1-SNAPSHOT'
sourceCompatibility = 1.8
mainClassName = "com.tutorialspoint.demo.DemoApplication"

repositories {
   mavenCentral()
}
dependencies {
   compile('org.springframework.boot:spring-boot-starter-web')
   testCompile('org.springframework.boot:spring-boot-starter-test')
}
```

主要 Spring Boot 应用程序类文件的代码如下：

```java
package com.tutorialspoint.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.web.servlet.support.SpringBootServletInitializer;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@SpringBootApplication
@RestController
public class DemoApplication extends SpringBootServletInitializer {
   @Override
   protected SpringApplicationBuilder configure(SpringApplicationBuilder application) {
      return application.sources(DemoApplication.class);
   }
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }

   @RequestMapping(value = "/")
   public String hello() {
      return "Hello World from Tomcat";
   }
}
```