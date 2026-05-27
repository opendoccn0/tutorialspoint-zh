# Spring Boot - Zuul 代理服务器和路由

---

Zuul Server 是一个网关应用程序，处理所有请求并进行微服务应用程序的动态路由。Zuul 服务器也称为边缘服务器。

## 简介

例如，`/api/user` 映射到用户服务，`/api/products` 映射到产品服务，Zuul Server 动态地将请求路由到相应的后端应用程序。

在本章中，我们将详细了解如何在 Spring Boot 中创建 Zuul Server 应用程序。

## 创建 Zuul 服务器应用程序

Zuul Server 与 Spring Cloud 依赖项捆绑在一起。您可以从 [Spring Initializer 页面](https://start.spring.io/) 下载 Spring Boot 项目并选择 Zuul Server 依赖项。

![创建 Zuul 服务器应用程序](img/8399b37cd479b7e37ae9ccb546b0d13e.png)

在主 Spring Boot 应用程序上添加 `@EnableZuulProxy` 注释。`@EnableZuulProxy` 注解用于使 Spring Boot 应用程序充当 Zuul 代理服务器。

```java
package com.tutorialspoint.zuulserver;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cloud.netflix.zuul.EnableZuulProxy;

@SpringBootApplication
@EnableZuulProxy
public class ZuulserverApplication {
   public static void main(String[] args) {
      SpringApplication.run(ZuulserverApplication.class, args);
   }
}
```

您必须在我们的构建配置文件中添加 Spring Cloud Starter Zuul 依赖项。

Maven 用户必须在 `pom.xml` 文件中添加以下依赖项 -

```xml
<dependency>
   <groupId>org.springframework.cloud</groupId>
   <artifactId>spring-cloud-starter-zuul</artifactId>
</dependency>
```

对于 Gradle 用户，请在 `build.gradle` 文件中添加以下依赖项

```groovy
compile('org.springframework.cloud:spring-cloud-starter-zuul')
```

对于 Zuul 路由，请在 `application.properties` 文件或 `application.yml` 文件中添加以下属性。

```properties
spring.application.name = zuulserver
zuul.routes.products.path = /api/demo/**
zuul.routes.products.url = http://localhost:8080/
server.port = 8111
```

这意味着对 `/api/demo/` 的 http 调用将转发到产品服务。例如，`/api/demo/products` 被转发到 `/products`。

yaml 文件用户可以使用如下所示的 `application.yml` 文件 -

```yaml
server:
   port: 8111
spring:
   application:  
      name: zuulserver
zuul:
   routes:
      products:
         path: /api/demo/**
         url: http://localhost:8080/
```

**注意** - 在通过 Zuul 代理路由之前，`http://localhost:8080/` 应用程序应该已经运行。

下面给出了完整的构建配置文件。

Maven 用户可以使用下面给出的 `pom.xml` 文件 -

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">

<modelVersion>4.0.0</modelVersion>
   <groupId>com.tutorialspoint</groupId>
   <artifactId>zuulserver</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <packaging>jar</packaging>

<name>zuulserver</name>
   <description>Demo project for Spring Boot</description>

<parent>
      <groupId>org.springframework.boot</groupId>
      <artifactId>spring-boot-starter-parent</artifactId>
      <version>1.5.9.RELEASE</version>
      <relativePath/> <!-- lookup parent from repository -->
   </parent>

<properties>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
      <project.reporting.outputEncoding>UTF-8</project.reporting.outputEncoding>
      <java.version>1.8</java.version>
      <spring-cloud.version>Edgware.RELEASE</spring-cloud.version>
   </properties>

<dependencies>
      <dependency>
         <groupId>org.springframework.cloud</groupId>
         <artifactId>spring-cloud-starter-zuul</artifactId>
      </dependency>

<dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
   </dependencies>

<dependencyManagement>
      <dependencies>
         <dependency>
            <groupId>org.springframework.cloud</groupId>
            <artifactId>spring-cloud-dependencies</artifactId>
            <version>${spring-cloud.version}</version>
            <type>pom</type>
            <scope>import</scope>
         </dependency>
      </dependencies>
   </dependencyManagement>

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

Gradle 用户可以使用下面给出的 `build.gradle` 文件 -

```groovy
buildscript {
   ext {
      springBootVersion = '1.5.9.RELEASE'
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
ext {
   springCloudVersion = 'Edgware.RELEASE'
}
dependencies {
   compile('org.springframework.cloud:spring-cloud-starter-zuul')
   testCompile('org.springframework.boot:spring-boot-starter-test')
}
dependencyManagement {
   imports {
      mavenBom "org.springframework.cloud:spring-cloud-dependencies:${springCloudVersion}"
   }
}
```

您可以创建可执行 JAR 文件，并使用下面给出的 Maven 或 Gradle 命令运行 Spring Boot 应用程序 -

对于 Maven，您可以使用下面给出的命令 -

```bash
mvn clean install
```

“BUILD SUCCESS”后，您可以在目标目录下找到JAR文件。

对于 Gradle，您可以使用下面给出的命令 -

```bash
gradle clean build
```

“BUILD SUCCESSFUL”后，您可以在 `build/libs` 目录下找到JAR文件。

现在，使用下面所示的命令运行 JAR 文件 -

```bash
java –jar <JARFILE>
```

您可以发现应用程序已在 Tomcat 端口 `8111` 上启动，如下所示。

![在 Tomcat Port_8111 上启动应用程序](img/5f102bfed323b22ac2aedae6d751d57a.png)

现在，在 Web 浏览器中点击 URL `http://localhost:8111/api/demo/products` ，您可以看到 `/products` REST Endpoint的输出，如下所示 -

![产品 REST 端点](img/b8535979a04cca6daa7a2360d114c4e9.png)