# Spring Boot - 国际化

国际化是一个使您的应用程序能够适应不同语言和地区而无需对源代码进行工程更改的过程。换句话说，国际化是本地化的准备。

在本章中，我们将详细学习如何在 Spring Boot 中实现国际化。

## 依赖关系

我们需要 `Spring Boot Starter Web` 和 `Spring Boot Starter Thymeleaf` 依赖项来在 Spring Boot 中开发 Web 应用程序。

### Maven

```xml
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-web</artifactId>
</dependency>

<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-thymeleaf</artifactId>
</dependency>
```

### Gradle

```groovy
compile('org.springframework.boot:spring-boot-starter-web')
compile group: 'org.springframework.boot', name: 'spring-boot-starter-thymeleaf'
```

## 区域解析器

我们需要确定您的应用程序的默认区域设置。我们需要在 Spring Boot 应用程序中添加 `LocaleResolver` bean。

```java
@Bean
public LocaleResolver localeResolver() {
   SessionLocaleResolver sessionLocaleResolver = new SessionLocaleResolver();
   sessionLocaleResolver.setDefaultLocale(Locale.US);
   return sessionLocaleResolver;
}
```

## LocaleChange 拦截器

`LocaleChangeInterceptor` 用于根据添加到请求的语言参数的值更改新的区域设置。

```java
@Bean
public LocaleChangeInterceptor localeChangeInterceptor() {
   LocaleChangeInterceptor localeChangeInterceptor = new LocaleChangeInterceptor();
   localeChangeInterceptor.setParamName("language");
   return localeChangeInterceptor;
}
```

为了达到这种效果，我们需要将 `LocaleChangeInterceptor` 添加到应用程序的注册表拦截器中。配置类应扩展 `WebMvcConfigurerAdapter` 类并重写 `addInterceptors()` 方法。

```java
@Override
public void addInterceptors(InterceptorRegistry registry) {
   registry.addInterceptor(localeChangeInterceptor());
}
```

## 消息来源

Spring Boot 应用程序默认从类路径下的 `src/main/resources` 文件夹中获取消息源。默认区域设置消息文件名应为 `messages.properties`，每个区域设置的文件应命名为 `messages_XX.properties`。"XX" 代表区域设置代码。

所有消息属性都应用作密钥对值。如果在区域设置中找不到任何属性，应用程序将使用 `messages.properties` 文件中的默认属性。

默认的 `messages.properties` 将如下所示：

```properties
welcome.text=Hi Welcome to Everyone
```

法语 `messages_fr.properties` 将如下所示：

```properties
welcome.text=Salut Bienvenue à tous
```

**注意** - 消息源文件应保存为 `UTF-8` 文件格式。

## HTML 文件

在 HTML 文件中，使用语法 `#{key}` 显示属性文件中的消息。

```html
<h1 th:text = "#{welcome.text}"></h1>
```

完整代码如下：

### Maven – pom.xml

```xml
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
      <relativePath />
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
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-thymeleaf</artifactId>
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

group = 'com.tutorialspoint'
version = '0.0.1-SNAPSHOT'
sourceCompatibility = 1.8

repositories {
   mavenCentral()
}
dependencies {
   compile('org.springframework.boot:spring-boot-starter-web')
   compile group: 'org.springframework.boot', name: 'spring-boot-starter-thymeleaf'
   testCompile('org.springframework.boot:spring-boot-starter-test')
}
```

主要的 Spring Boot 应用程序类文件如下：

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

控制器类文件如下：

```java
package com.tutorialspoint.demo.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.RequestMapping;

@Controller
public class ViewController {
   @RequestMapping("/locale")
   public String locale() {
      return "locale";
   }
}
```

支持国际化的配置类：

```java
package com.tutorialspoint.demo;

import java.util.Locale;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.servlet.LocaleResolver;
import org.springframework.web.servlet.config.annotation.InterceptorRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurerAdapter;
import org.springframework.web.servlet.i18n.LocaleChangeInterceptor;
import org.springframework.web.servlet.i18n.SessionLocaleResolver;

@Configuration
public class Internationalization extends WebMvcConfigurerAdapter {
   @Bean
   public LocaleResolver localeResolver() {
      SessionLocaleResolver sessionLocaleResolver = new SessionLocaleResolver();
      sessionLocaleResolver.setDefaultLocale(Locale.US);
      return sessionLocaleResolver;
   }
   @Bean
   public LocaleChangeInterceptor localeChangeInterceptor() {
      LocaleChangeInterceptor localeChangeInterceptor = new LocaleChangeInterceptor();
      localeChangeInterceptor.setParamName("language");
      return localeChangeInterceptor;
   }
   @Override
   public void addInterceptors(InterceptorRegistry registry) {
      registry.addInterceptor(localeChangeInterceptor());
   }
}
```

消息源 – `messages.properties` 如图所示：

```properties
welcome.text = Hi Welcome to Everyone
```

消息源 – `message_fr.properties` 如图所示：

```properties
welcome.text = Salut Bienvenue à tous
```

HTML 文件 `locale.html` 应放置在类路径上的 `templates` 目录下，如下所示：

```html
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "ISO-8859-1"/>
      <title>Internationalization</title>
   </head>
   <body>
      <h1 th:text = "#{welcome.text}"></h1>
   </body>
</html>
```

您可以创建可执行 JAR 文件，并使用以下 Maven 或 Gradle 命令运行 Spring boot 应用程序：

对于 Maven，请使用以下命令：

```bash
mvn clean install
```

“BUILD SUCCESS” 后，您可以在目标目录下找到JAR文件。

对于 Gradle，使用以下命令：

```bash
gradle clean build
```

“BUILD SUCCESSFUL” 后，您可以在 `build/libs` 目录下找到JAR文件。

现在，使用如下所示的命令运行 JAR 文件：

```bash
java –jar <JARFILE>
```

您会发现应用程序已在 Tomcat 端口 8080 上启动。

![在 Tomcat Port_8080 上启动应用程序](img/2bfc896ab2d38d1f586930ff82ea97b3.png)

现在在 Web 浏览器中输入 URL `http://localhost:8080/locale`，您可以看到以下输出：

![输出网页浏览器](img/b0ad230509ce754137f7a98691bd8097.png)

URL `http://localhost:8080/locale?language=fr` 将为您提供如下所示的输出：

![输出 Web 浏览器 Salut Bienvenue](img/0726cd3ba3782aa69fed3b74c5f94e38.png)