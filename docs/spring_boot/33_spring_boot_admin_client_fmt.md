# Spring Boot - 管理客户端

要通过 Spring Boot Admin Server 监视和管理微服务应用程序，您应该添加 Spring Boot Admin 启动器客户端依赖项，并将管理服务器 URI 指出到应用程序属性文件中。

**注意** - 为了监视应用程序，您应该为微服务应用程序启用 Spring Boot Actuator Endpoints。

## 配置依赖项

首先，在构建配置文件中添加以下 Spring Boot Admin 启动器客户端依赖项和 Spring Boot 启动器执行器依赖项。

Maven 用户可以在 `pom.xml` 文件中添加以下依赖项：

```
<dependency>
   <groupId>de.codecentric</groupId>
   <artifactId>spring-boot-admin-starter-client</artifactId>
   <version>1.5.5</version>
</dependency>
<dependency>
   <groupId>org.springframework.boot</groupId>
   <artifactId>spring-boot-starter-actuator</artifactId>
</dependency>
```

Gradle 用户可以在 `build.gradle` 文件中添加以下依赖项。

```
compile group: 'de.codecentric', name: 'spring-boot-admin-starter-client', version: '1.5.5'
compile('org.springframework.boot:spring-boot-starter-actuator')
```

## 配置应用属性

现在，将 Spring Boot 管理服务器 URL 添加到应用程序属性文件中。

对于属性文件用户，请在 `application.properties` 文件中添加以下属性。

```
spring.boot.admin.url = http://localhost:9090/
```

对于 YAML 用户，请在 `application.yml` 文件中添加以下属性。

```
spring:
   boot:
      admin:
         url: http://localhost:9000/
```

## 运行应用程序

现在，创建一个可执行 JAR 文件，并使用以下 Maven 或 Gradle 命令运行 Spring Boot 应用程序。

对于 Maven，您可以使用如下所示的命令：

```
mvn clean install
```

“BUILD SUCCESS”后，您可以在目标目录下找到 JAR 文件。

对于 Gradle，您可以使用如下所示的命令：

```
gradle clean build
```

“BUILD SUCCESSFUL”后，您可以在 `build/libs` 目录下找到 JAR 文件。

现在，使用所示命令运行 JAR 文件：

```
java –jar <JARFILE>
```

## 查看结果

现在，应用程序已在 Tomcat 端口 `9090` 上启动，如下所示：

![Tomcat 端口 9090 输出](img/50fd6849ed6e6cea2880eec685627d2c.png)

现在，从 Web 浏览器中输入以下 URL，即可看到您的 Spring Boot 应用程序已在 Spring Boot Admin Server 中注册。

```
http://localhost:9090/
```

![Spring Boot 管理服务器](img/bfdfd393f2c2eb3805915873260cbf2d.png)

现在，单击**“详细信息”**按钮，然后在管理服务器 UI 中查看执行器端点。

![管理服务器 UI 中的执行器端点](img/1a904a928a3711f14c47654f6b39acf4.png)