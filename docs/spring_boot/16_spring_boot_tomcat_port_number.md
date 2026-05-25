# Spring Boot - Tomcat 端口号

* * *

Spring Boot 允许您在不同的端口号上多次运行同一应用程序。在本章中，您将详细了解这一点。请注意，默认端口号为 8080。

## 自定义端口

在**application.properties**文件中，我们可以为属性server.port设置自定义端口号

```
server.port = 9090

```

在**application.yml**文件中，您可以找到如下内容 -

```
server: 
   port: 9090

```

## 随机端口

在**application.properties**文件中，我们可以为属性server.port设置随机端口号

```
server.port = 0

```

在**application.yml**文件中，您可以找到如下内容 -

```
server: 
   port: 0

```

**注意**- 如果启动 Spring Boot 应用程序时**server.port**号为 0，Tomcat 将使用随机端口号。