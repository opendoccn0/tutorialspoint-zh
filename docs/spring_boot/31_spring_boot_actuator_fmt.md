# Spring Boot - 执行器

Spring Boot Actuator 提供安全端点来监视和管理 Spring Boot 应用程序。默认情况下，所有执行器端点都是安全的。在本章中，您将详细了解如何为您的应用程序启用 Spring Boot 执行器。

## 启用 Spring Boot 执行器

要为 Spring Boot 应用程序启用 Spring Boot 执行器端点，我们需要在构建配置文件中添加 Spring Boot Starter 执行器依赖项。

Maven 用户可以在`pom.xml`文件中添加以下依赖项。

```xml
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-actuator</artifactId>
</dependency>
```

Gradle 用户可以在`build.gradle`文件中添加以下依赖项。

```groovy
compile group: 'org.springframework.boot', name: 'spring-boot-starter-actuator'
```

在`application.properties`文件中，我们需要禁用执行器端点的安全性。

```properties
management.security.enabled = false
```

YAML 文件用户可以在`application.yml`文件中添加以下属性。

```yaml
management:
   security:
      enabled: false
```

如果要使用单独的端口号来访问 Spring boot 执行器端点，请在`application.properties`文件中添加管理端口号。

```properties
management.port = 9000
```

YAML 文件用户可以在`application.yml`文件中添加以下属性。

```yaml
management:
   port: 9000
```

现在，您可以创建可执行 JAR 文件，并使用以下 Maven 或 Gradle 命令运行 Spring Boot 应用程序。

对于 Maven，您可以使用以下命令 -

```bash
mvn clean install
```

“BUILD SUCCESS”后，您可以在目标目录下找到JAR文件。

对于 Gradle，您可以使用以下命令 -

```bash
gradle clean build
```

“BUILD SUCCESSFUL”后，您可以在`build/libs`目录下找到JAR文件。

现在，您可以使用以下命令运行 JAR 文件 -

```bash
java –jar <JARFILE>
```

现在，应用程序已在 Tomcat 端口 8080 上启动。请注意，如果您指定了管理端口号，则同一应用程序将在两个不同的端口号上运行。

![Tomcat端口Startedc应用](img/ae94573d974d19b00a42ab2cfe5971bf.png)

下面给出了一些重要的 Spring Boot Actuator 端点。您可以在网络浏览器中输入它们并监控您的应用程序。

| 端点 | 用法 |
| --- | --- |
| `/指标` | 查看应用程序指标，例如已用内存、可用内存、线程、类、系统正常运行时间等。 |
| `/环境` | 查看应用程序中使用的环境变量列表。 |
| `/豆子` | 查看 Spring bean 及其类型、范围和依赖关系。 |
| `/健康` | 查看应用程序运行状况 |
| `/信息` | 查看Spring Boot应用程序的信息。 |
| `/痕迹` | 查看 Rest 端点的跟踪列表。 |