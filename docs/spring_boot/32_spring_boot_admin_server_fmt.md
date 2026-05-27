# Spring Boot - 管理服务器

使用 Spring Boot Actuator Endpoint 监控应用程序有点困难。因为，如果您有“n”个应用程序，则每个应用程序都有单独的执行器端点，从而使监控变得困难。Spring Boot Admin Server 是一个用于管理和监控微服务应用程序的应用程序。

为了处理这种情况，CodeCentric Team 提供了一个 Spring Boot 管理 UI，用于在一个位置管理和监控所有 Spring Boot 应用程序 Actuator 端点。

为了构建 Spring Boot 管理服务器，我们需要在构建配置文件中添加以下依赖项。

## Maven 依赖

Maven 用户可以在 `pom.xml` 文件中添加以下依赖项 -

```xml
<dependency>
   <groupId>de.codecentric</groupId>
   <artifactId>spring-boot-admin-server</artifactId>
   <version>1.5.5</version>
</dependency>
<dependency>
   <groupId>de.codecentric</groupId>
   <artifactId>spring-boot-admin-server-ui</artifactId>
   <version>1.5.5</version>
</dependency>
```

## Gradle 依赖

Gradle 用户可以在 `build.gradle` 文件中添加以下依赖项 -

```gradle
compile group: 'de.codecentric', name: 'spring-boot-admin-server', version: '1.5.5'
compile group: 'de.codecentric', name: 'spring-boot-admin-server-ui', version: '1.5.5'
```

## 启用管理服务器

在主 Spring Boot 应用程序类文件中添加 `@EnableAdminServer` 注释。`@EnableAdminServer` 注解用于使您作为管理服务器监视所有其他微服务。

```java
package com.tutorialspoint.adminserver;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import de.codecentric.boot.admin.config.EnableAdminServer;

@SpringBootApplication
@EnableAdminServer
public class AdminserverApplication {   
   public static void main(String[] args) {
      SpringApplication.run(AdminserverApplication.class, args);
   }
}
```

## 应用程序配置

现在，在 `application.properties` 文件中定义 `server.port` 和应用程序名称，如下所示 -

```properties
server.port = 9090
spring.application.name = adminserver
```

对于 YAML 用户，请使用以下属性在 `application.yml` 文件中定义端口号和应用程序名称。

```yaml
server:
   port: 9090
spring:
   application:
      name: adminserver
```

## 完整构建配置

### 对于 Maven 用户 – `pom.xml`

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">

<modelVersion>4.0.0</modelVersion>
   <groupId>com.tutorialspoint</groupId>
   <artifactId>adminserver</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <packaging>jar</packaging>

<name>adminserver</name>
   <description>Demo project for Spring Boot</description>

<parent>
      <groupId>org.springframework.boot</groupId>
      <artifactId>spring-boot-starter-parent</artifactId>
      <version>1.5.9.RELEASE</version>
      <relativePath /> <!-- lookup parent from repository -->
   </parent>

<properties>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
      <project.reporting.outputEncoding>UTF-8</project.reporting.outputEncoding>
      <java.version>1.8</java.version>
   </properties>

<dependencies>
      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter</artifactId>
      </dependency>

<dependency>
         <groupId>de.codecentric</groupId>
         <artifactId>spring-boot-admin-server</artifactId>
         <version>1.5.5</version>
      </dependency>

<dependency>
         <groupId>de.codecentric</groupId>
         <artifactId>spring-boot-admin-server-ui</artifactId>
         <version>1.5.5</version>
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

### 对于 Gradle 用户 – `build.gradle` 文件

```gradle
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
dependencies {
   compile('org.springframework.boot:spring-boot-starter')
   compile group: 'de.codecentric', name: 'spring-boot-admin-server', version: '1.5.5'
   compile group: 'de.codecentric', name: 'spring-boot-admin-server-ui', version: '1.5.5'   
   testCompile('org.springframework.boot:spring-boot-starter-test')
}
```

## 构建与运行

您可以创建可执行 JAR 文件，并使用以下 Maven 或 Gradle 命令运行 Spring Boot 应用程序 -

对于 Maven，请使用此处显示的命令 -

```bash
mvn clean install
```

“BUILD SUCCESS”后，您可以在目标目录下找到 JAR 文件。

对于 Gradle，请使用此处显示的命令 -

```bash
gradle clean build
```

“BUILD SUCCESSFUL”后，您可以在 `build/libs` 目录下找到 JAR 文件。

现在，使用下面给出的命令运行 JAR 文件 -

```bash
java –jar <JARFILE>
```

现在，应用程序已在 Tomcat 端口 `9090` 上启动，如下所示 -

![Tomcat 端口 9090 输出](img/50fd6849ed6e6cea2880eec685627d2c.png)

现在，从 Web 浏览器中点击以下 URL，即可查看管理服务器 UI。

`http://localhost:9090/`

![Web 浏览器管理服务器 UI](img/1f1e9a9e4171d03d03cf6c105351510b.png)