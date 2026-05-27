# Spring Boot - 启用 Swagger2

Swagger2 是一个开源项目，用于为 RESTful Web 服务生成 REST API 文档。它提供了一个用户界面，可通过网络浏览器访问我们的 RESTful Web 服务。

## 添加依赖项

要在 Spring Boot 应用程序中启用 Swagger2，您需要在我们的构建配置文件中添加以下依赖项。

### Maven

```
<dependency>
   <groupId>io.springfox</groupId>
   <artifactId>springfox-swagger2</artifactId>
   <version>2.7.0</version>
</dependency>
<dependency>
   <groupId>io.springfox</groupId>
   <artifactId>springfox-swagger-ui</artifactId>
   <version>2.7.0</version>
</dependency>
```

### Gradle

对于 Gradle 用户，请在 `build.gradle` 文件中添加以下依赖项。

```
compile group: 'io.springfox', name: 'springfox-swagger2', version: '2.7.0'
compile group: 'io.springfox', name: 'springfox-swagger-ui', version: '2.7.0'
```

## 启用 Swagger2

现在，在主 Spring Boot 应用程序中添加 `@EnableSwagger2` 注释。`@EnableSwagger2` 注解用于为 Spring Boot 应用程序启用 Swagger2。

主要 Spring Boot 应用程序的代码如下所示：

```
package com.tutorialspoint.swaggerdemo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import springfox.documentation.swagger2.annotations.EnableSwagger2;

@SpringBootApplication
@EnableSwagger2
public class SwaggerDemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(SwaggerDemoApplication.class, args);
   }
}
```

## 配置 Docket

接下来，创建 `Docket` Bean 来为您的 Spring Boot 应用程序配置 Swagger2。我们需要定义基础包来为 Swagger2 配置 REST API。

```
@Bean
public Docket productApi() {
   return new Docket(DocumentationType.SWAGGER_2).select()
      .apis(RequestHandlerSelectors.basePackage("com.tutorialspoint.swaggerdemo")).build();
}
```

## 主应用程序类

现在，将此 bean 添加到主 Spring Boot 应用程序类文件本身中，您的主 Spring Boot 应用程序类将如下所示：

```
package com.tutorialspoint.swaggerdemo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

import springfox.documentation.builders.RequestHandlerSelectors;
import springfox.documentation.spi.DocumentationType;
import springfox.documentation.spring.web.plugins.Docket;
import springfox.documentation.swagger2.annotations.EnableSwagger2;

@SpringBootApplication
@EnableSwagger2
public class SwaggerDemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(SwaggerDemoApplication.class, args);
   }
   @Bean
   public Docket productApi() {
      return new Docket(DocumentationType.SWAGGER_2).select()
         .apis(RequestHandlerSelectors.basePackage("com.tutorialspoint.swaggerdemo")).build();
   }
}
```

## 添加 Web 依赖

现在，在构建配置文件中添加以下 Spring Boot Starter Web 依赖项以编写 REST 端点，如下所示：

### Maven

Maven 用户可以在 `pom.xml` 文件中添加以下依赖项：

```
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-web</artifactId>
</dependency>
```

### Gradle

Gradle 用户可以在 `build.gradle` 文件中添加以下依赖项：

```
compile('org.springframework.boot:spring-boot-starter-web')
```

## 创建 REST 控制器

现在，在 Rest Controller 文件中构建两个简单的 RESTful Web 服务 GET 和 POST 的代码如下所示：

```
package com.tutorialspoint.swaggerdemo;

import java.util.ArrayList;
import java.util.List;

import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class SwaggerAPIController {
   @RequestMapping(value = "/products", method = RequestMethod.GET)
   public List<String> getProducts() {
      List<String> productsList = new ArrayList<>();
      productsList.add("Honey");
      productsList.add("Almond");
      return productsList;
   }
   @RequestMapping(value = "/products", method = RequestMethod.POST)
   public String createProduct() {
      return "Product is saved successfully";
   }
}
```

## 完整构建配置

完整的构建配置文件如下：

### Maven – pom.xml

```
<?xml version = "1.0" encoding = "UTF-8"?>
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/xsd/maven-4.0.0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>com.tutorialspoint</groupId>
   <artifactId>swagger-demo</artifactId>
   <version>0.0.1-SNAPSHOT</version>
   <packaging>jar</packaging>
   <name>swagger-demo</name>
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
         <artifactId>spring-boot-starter-web</artifactId>
      </dependency>
      <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
      <dependency>
         <groupId>io.springfox</groupId>
         <artifactId>springfox-swagger2</artifactId>
         <version>2.7.0</version>
      </dependency>
      <dependency>
         <groupId>io.springfox</groupId>
         <artifactId>springfox-swagger-ui</artifactId>
         <version>2.7.0</version>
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

### Gradle – build.gradle

```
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
} dependencies {
   compile('org.springframework.boot:spring-boot-starter-web')
   testCompile('org.springframework.boot:spring-boot-starter-test')
   compile group: 'io.springfox', name: 'springfox-swagger2', version: '2.7.0'
   compile group: 'io.springfox', name: 'springfox-swagger-ui', version: '2.7.0'
}
```

## 运行应用程序

您可以创建可执行 JAR 文件，并使用以下 Maven 或 Gradle 命令运行 Spring Boot 应用程序。

对于 Maven，您可以使用此处显示的命令：

```
mvn clean install
```

“BUILD SUCCESS”后，您可以在目标目录下找到JAR文件。

对于 Gradle，您可以使用如下所示的命令：

```
gradle clean build
```

“BUILD SUCCESSFUL”后，您可以在`build/libs`目录下找到JAR文件。

现在，使用此处显示的命令运行 JAR 文件：

```
java –jar <JARFILE>
```

现在，应用程序将在 Tomcat 端口 `8080` 上启动，如下所示：

![在Tomcat端口8080上启动应用程序](img/2bfc896ab2d38d1f586930ff82ea97b3.png)

现在，在 Web 浏览器中点击 URL 并查看 Swagger API 功能。

`http://localhost:8080/swagger-ui.html`

![Swagger API 功能](img/af205454af7fd5fa154ddbfba80d0604.png)