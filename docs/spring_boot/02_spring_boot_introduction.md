# Spring Boot - 简介

* * *

Spring Boot 是一个基于 Java 的开源框架，用于创建微服务。它由 Pivotal Team 开发，用于构建独立且生产就绪的 Spring 应用程序。本章将向您介绍 Spring Boot 并熟悉其基本概念。

## 什么是微服务？

微服务是一种允许开发人员独立开发和部署服务的架构。每个服务运行都有自己的进程，从而实现了支持业务应用的轻量级模型。

### 优点

微服务为其开发人员提供以下优势 -

*   轻松部署
*   简单的可扩展性
*   与容器兼容
*   最低配置
*   更少的生产时间

## 什么是 Spring Boot？

**Spring Boot 为 Java 开发人员提供了一个良好的平台来开发可以运行**的独立且生产级的 Spring 应用程序。您可以从最少的配置开始，而不需要整个 Spring 配置设置。

### 优点

Spring Boot 为其开发人员提供了以下优势 -

*   易于理解和开发Spring应用程序
*   提高生产力
*   减少开发时间

### 目标

Spring Boot 的设计目标如下：

*   避免Spring中复杂的XML配置
*   以更简单的方式开发生产就绪的 Spring 应用程序
*   减少开发时间并独立运行应用程序
*   提供更简单的应用程序入门方法

## 为什么选择 Spring Boot？

您可以选择 Spring Boot，因为它提供的功能和优点如下 -

*   它提供了一种灵活的方法来配置 Java Bean、XML 配置和数据库事务。

*   它提供强大的批处理功能并管理 REST 端点。

*   在 Spring Boot 中，一切都是自动配置的；无需手动配置。

*   它提供基于注释的 spring 应用程序

*   简化依赖管理

*   它包括嵌入式 Servlet 容器

## 它是如何工作的？

Spring Boot 会根据您使用**@EnableAutoConfiguration**注解添加到项目中的依赖项自动配置您的应用程序。例如，如果 MySQL 数据库位于您的类路径上，但您尚未配置任何数据库连接，则 Spring Boot 会自动配置内存数据库。

**Spring Boot应用程序的入口点是包含@SpringBootApplication**注解和main方法的类。

**Spring Boot使用@ComponentScan**注解自动扫描项目中包含的所有组件。

## Spring 启动启动器

对于大型项目来说，处理依赖管理是一项艰巨的任务。Spring Boot 通过为开发人员提供一组依赖项来解决这个问题。

例如，如果你想使用 Spring 和 JPA 来访问数据库，那么在你的项目中包含**spring-boot-starter-data-jpa依赖就足够了。**

请注意，所有 Spring Boot 启动程序都遵循相同的命名模式**spring-boot-starter-** *，其中 * 表示它是应用程序的一种类型。

### 例子

请参阅下面解释的以下 Spring Boot 启动器以更好地理解 -

**Spring Boot Starter Actuator 依赖项**用于监视和管理您的应用程序。其代码如下所示 -

```
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-actuator</artifactId>
</dependency>

```

**Spring Boot Starter Security 依赖项**用于 Spring Security。其代码如下所示 -

```
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-security</artifactId>
</dependency>

```

**Spring Boot Starter Web 依赖项**用于编写 Rest Endpoints。其代码如下所示 -

```
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-web</artifactId>
</dependency>

```

**Spring Boot Starter Thyme Leaf 依赖项**用于创建 Web 应用程序。其代码如下所示 -

```
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-thymeleaf</artifactId>
</dependency>

```

**Spring Boot Starter Test 依赖**用于编写测试用例。其代码如下所示 -

```
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-test</artifactId>
</dependency>

```

## 自动配置

Spring Boot 自动配置会根据您在项目中添加的 JAR 依赖项自动配置您的 Spring 应用程序。例如，如果 MySQL 数据库位于您的类路径上，但您尚未配置任何数据库连接，则 Spring Boot 会自动配置内存数据库。

为此，您需要在主类文件中添加**@EnableAutoConfiguration**注释或**@SpringBootApplication注释。**然后，您的 Spring Boot 应用程序将自动配置。

请观察以下代码以更好地理解 -

```
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.EnableAutoConfiguration;

@EnableAutoConfiguration
public class DemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
}

```

## Spring引导应用程序

**Spring Boot应用程序的入口点是包含@SpringBootApplication**注释的类。该类应该具有运行 Spring Boot 应用程序的 main 方法。**@SpringBootApplication**注解包括自动配置、组件扫描和Spring Boot配置。

如果在类中添加了**@SpringBootApplication**注解，则不需要添加**@EnableAutoConfiguration、@ComponentScan**和**@SpringBootConfiguration**注解。@SpringBootApplication注释**包括**所有其他注释。

请观察以下代码以更好地理解 -

```
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
}

```

## 组件扫描

当应用程序初始化时，Spring Boot 应用程序会扫描所有 bean 和包声明。您需要为类文件添加**@ComponentScan**注释来扫描项目中添加的组件。

请观察以下代码以更好地理解 -

```
import org.springframework.boot.SpringApplication;
import org.springframework.context.annotation.ComponentScan;

@ComponentScan
public class DemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
}

```