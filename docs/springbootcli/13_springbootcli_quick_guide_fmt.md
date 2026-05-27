# Spring Boot CLI - 快速指南

## Spring Boot CLI - 概述

Spring Boot CLI 是 Spring Boot 的命令行界面。它可用于快速启动 Spring。它可以运行 Groovy 脚本，这意味着开发人员无需编写样板代码；所需要的只是关注业务逻辑。Spring Boot CLI 是创建基于 Spring 的应用程序的最快方法。

## 特征

在本节中，我们将了解 Spring Boot CLI 的不同功能 -

*   它提供了一个从命令提示符运行和测试 Spring Boot 应用程序的接口。
*   它在内部使用 Spring Boot Starter 和 Spring Boot AutoConfigurate 组件来解析所有依赖项并执行应用程序。
*   它包含 Groovy 编译器和 Grape 依赖管理器。
*   它支持 Groovy 脚本，无需外部安装 Groovy。
*   它添加了 Spring Boot 默认值并自动解决所有依赖项。

## Spring Boot CLI - 环境设置

Spring是一个基于Java的框架；因此，我们需要先安装 JDK。以下是设置 Spring Boot CLI 以及 JDK 安装所需的步骤。

### 步骤 1 设置 Java 开发工具包 (JDK)

[您可以从 Oracle 的 Java 站点 - Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载最新版本的 SDK 。您将在下载的文件中找到安装 JDK 的说明，按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

如果您运行的是 Windows 并已将 JDK 安装在 `C:\jdk-11.0.11` 中，则必须将以下行放入 `C:\autoexec.bat` 文件中。

```
set PATH=C:\jdk-11.0.11;%PATH% 
set JAVA_HOME=C:\jdk-11.0.11 
```

或者，在 Windows NT/2000/XP 上，您必须右键单击“我的电脑”，选择“属性”→“高级”→“环境变量”。然后，您必须更新 `PATH` 值并单击“确定”按钮。

在 Unix（Solaris、Linux 等）上，如果 SDK 安装在 `/usr/local/jdk-11.0.11` 中并且您使用 C shell，则必须将以下内容放入 `.cshrc` 文件中。

```
setenv PATH /usr/local/jdk-11.0.11/bin:$PATH 
setenv JAVA_HOME /usr/local/jdk-11.0.11
```

### 第 2 步 - 安装 Spring Boot CLI

[您可以从 https://repo.spring.io/release/org/springframework/boot/spring-boot-cli/ 下载最新版本的 Spring Boot CLI API 作为 ZIP 存档。](https://repo.spring.io/release/org/springframework/boot/spring-boot-cli/)下载安装程序后，将 zip 发行版解压到方便的位置。例如，Windows 上的 `E:\Test\spring-boot-cli-2.6.3` 或 Linux/Unix 上的 `/usr/local/spring-boot-cli-2.6.3`。

确保在此目录中正确设置 `CLASSPATH` 变量，否则在运行应用程序时将遇到问题。

或者在命令提示符中临时设置路径来运行 Spring Boot 应用程序，如下所示 -

```
E:/Test/> set path=E:\Test\spring-boot-cli-2.6.3-bin\spring-2.6.3\bin;%PATH%
```

### 第 3 步 - 验证安装

在命令提示符下运行以下命令来验证安装 -

```
E:/Test/> spring --version
```

它应该打印以下输出，确认安装成功 -

```
Spring CLI v2.6.3
```

## Spring Boot CLI - Hello World 示例

在此示例中，我们将创建一个基于 Spring Boot + MVC + Rest 的 Web 应用程序。

### 第1步：创建源文件夹

在 `E:\Test` 文件夹中创建文件夹 `FirstApplication`。

### 第2步：创建源文件

使用以下源代码在 `E:\Test` 文件夹中创建 `FirstApplication.groovy` 文件。

```
@RestController
class FirstApplication {
   @RequestMapping("/")
   String welcome() {
      "Welcome to TutorialsPoint.Com"
   }
}
```

### 第 3 步：运行应用程序

输入以下命令

```
E:/Test/> spring run FirstApplication.groovy
```

现在 Spring Boot CLI 将开始运行，下载所需的依赖项，运行嵌入式 tomcat，部署应用程序并启动它。您可以在控制台上看到以下输出。

```
E:\Test>spring run FirstApplication.groovy
Resolving dependencies...............................

  .   ____          _            __ _ _
 /\\ / ___'_ __ _ _(_)_ __  __ _ \ \ \ \
( ( )\___ | '_ | '_| | '_ \/ _` | \ \ \ \
 \\/  ___)| |_)| | | | | || (_| |  ) ) ) )
  '  |____| .__|_| |_|_| |_\__, | / / / /
 =========|_|==============|___/=/_/_/_/
 :: Spring Boot ::                (v2.6.3)

2022-02-03 11:12:42.683  INFO 6956 --- [       runner-0] o.s.boot.SpringApplication               : Starting application using Java 11.0.11 on DESKTOP-86KD9FC with PID 6956 (started by intel in F:\Test)
2022-02-03 11:12:42.710  INFO 6956 --- [       runner-0] o.s.boot.SpringApplication               : No active profile set, falling back to default profiles: default
2022-02-03 11:12:45.110  INFO 6956 --- [       runner-0] o.s.b.w.embedded.tomcat.TomcatWebServer  : Tomcat initialized with port(s): 8080 (http)
2022-02-03 11:12:45.138  INFO 6956 --- [       runner-0] o.apache.catalina.core.StandardService   : Starting service [Tomcat]
2022-02-03 11:12:45.139  INFO 6956 --- [       runner-0] org.apache.catalina.core.StandardEngine  : Starting Servlet engine: [Apache Tomcat/9.0.56]
2022-02-03 11:12:45.229  INFO 6956 --- [       runner-0] org.apache.catalina.loader.WebappLoader  : Unknown class loader [org.springframework.boot.cli.compiler.ExtendedGroovyClassLoader$DefaultScopeParentClassLoader@8646db9] of class [class org.springframework.boot.cli.compiler.ExtendedGroovyClassLoader$DefaultScopeParentClassLoader]
2022-02-03 11:12:45.333  INFO 6956 --- [       runner-0] o.a.c.c.C.[Tomcat].[localhost].[/]       : Initializing Spring embedded WebApplicationContext
2022-02-03 11:12:45.333  INFO 6956 --- [       runner-0] w.s.c.ServletWebServerApplicationContext : Root WebApplicationContext: initialization completed in 2124 ms
2022-02-03 11:12:46.901  INFO 6956 --- [       runner-0] o.s.b.w.embedded.tomcat.TomcatWebServer  : Tomcat started on port(s): 8080 (http) with context path ''
2022-02-03 11:12:46.930  INFO 6956 --- [       runner-0] o.s.boot.SpringApplication               : Started application in 5.416 seconds (JVM running for 49.049)
2022-02-03 11:13:48.910  INFO 6956 --- [nio-8080-exec-1] o.a.c.c.C.[Tomcat].[localhost].[/]       : Initializing Spring DispatcherServlet 'dispatcherServlet'
2022-02-03 11:13:48.912  INFO 6956 --- [nio-8080-exec-1] o.s.web.servlet.DispatcherServlet        : Initializing Servlet 'dispatcherServlet'
2022-02-03 11:13:48.915  INFO 6956 --- [nio-8080-exec-1] o.s.web.servlet.DispatcherServlet        : Completed initialization in 3 ms
```

### 第四步：在浏览器中浏览应用程序

我们基于弹簧的休息应用程序现已准备就绪。打开 url 作为 `http://localhost:8080/`，您将看到以下输出。

```
Welcome to TutorialsPoint.Com
```

### 需要考虑的要点

Spring CLI 执行以下操作。

*   所有依赖 JAR 仅在第一次下载。
*   Spring CLI会根据代码中使用的类和注释自动检测要下载哪些依赖JAR。
*   最后编译代码，将 war 部署到嵌入式 tomcat 上，在默认端口 8080 上启动嵌入式 tomcat 服务器。

## “抢”依赖性扣除

标准 Groovy 代码库包含 `@Grab` 注释，以便可以声明对第三方库的依赖关系。使用 `@Grab` 注释，Grape Dependency Manager 以与 Maven/Gradle 类似的方式下载 jar，无需任何构建工具。Spring Boot 尝试根据代码推断所需的库。例如，使用 `@RestController` 告诉我们要获取 "Tomcat" 和 "Spring MVC" 库。

### 获取提示

下表详细介绍了 Spring Boot 用于下载第三方库的提示 -

| 序号 | 下载/链接的提示和依赖性 |
| :--- | :--- |
| 1 | `JdbcTemplate`、`NamedParameterJdbcTemplate`、`数据源` JDBC应用程序 |
| 2 | `@EnableJms` JMS应用 |
| 3 | `@EnableCaching` 缓存抽象 |
| 4 | `@Test` 联合单元 |
| 5 | `@EnableRabbit` RabbitMQ |
| 6 | `@EnableReactor` 反应堆项目 |
| 7 | `ExtensionSpecification` 斯波克测试 |
| 8 | `@EnableBatchProcessing` 春季批次 |
| 9 | `@MessageEndpoint`、`@EnableIntegrationPatterns` 弹簧集成 |
| 10 | `@EnableDeviceResolver` 春季手机 |
| 11 | `@Controller`、`@RestController`、`@EnableWebMvc` Spring MVC + 嵌入式 Tomcat |
| 12 | `@EnableWebSecurity` 春季安全 |
| 13 | `@EnableTransactionManagement` Spring事务管理 |

## “抢”坐标推演

即使不指定组或版本，我们也可以使用 `@Grab` 注释指定依赖项。例如，

```
@Grab('antlr')
```

现在，Spring Boot CLI 将下载 2.7.7 版本的 antlr，因为它存在于 Spring Boot 2.6.3 版本的默认依赖项元数据中。Spring Boot 默认维护其 CLI、Maven 依赖管理和 Gradle 插件中提供的所有依赖版本。每当我们声明默认依赖项元数据中存在的任何工件的依赖项而不声明版本时，将使用其表中列出的版本。

下表显示了 Spring Boot CLI 2.6.3 版本的默认元数据中包含的所有依赖项及其版本。

| 组ID | 工件 ID | 版本 |
| 蚂蚁金服 | 蚂蚁金服 | 2.7.7 |
| ch.qos.logback | 登录访问 | 1.2.10 |
| ch.qos.logback | logback-经典 | 1.2.10 |
| ch.qos.logback | logback核心 | 1.2.10 |
| com.atomikos | 事务-jdbc | 4.0.6 |
| com.atomikos | 事务-jms | 4.0.6 |
| com.atomikos | 事务-jta | 4.0.6 |
| com.couchbase.client | java客户端 | 3.2.4 |
| com.datastax.oss | java驱动核心 | 4.13.0 |
| com.datastax.oss | java 驱动程序核心着色 | 4.13.0 |
| com.datastax.oss | java 驱动程序映射器处理器 | 4.13.0 |
| com.datastax.oss | java 驱动程序映射器运行时 | 4.13.0 |
| com.datastax.oss | java-driver-metrics-千分尺 | 4.13.0 |
| com.datastax.oss | java-driver-metrics-microprofile | 4.13.0 |
| com.datastax.oss | java 驱动程序查询生成器 | 4.13.0 |
| com.datastax.oss | java-驱动程序-shaded-guava | 25.1-jre-graal-sub-1 |
| com.datastax.oss | java 驱动程序测试基础设施 | 4.13.0 |
| com.datastax.oss | 本机协议 | 1.5.0 |
| com.fasterxml | 同学 | 1.5.1 |
| com.fasterxml.jackson.core | Jackson 注释 | 2.13.1 |
| com.fasterxml.jackson.core | Jackson核心 | 2.13.1 |
| com.fasterxml.jackson.core | Jackson数据绑定 | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式 avro | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式 cbor | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式-csv | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式 | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式属性 | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式 protobuf | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式微笑 | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式 toml | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式 xml | 2.13.1 |
| com.fasterxml.jackson.dataformat | Jackson数据格式 yaml | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson 数据类型 Eclipse 集合 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型番石榴 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型 hibernate4 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型 hibernate5 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型 hibernate5-jakarta | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson 数据类型-hppc | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型-jakarta-jsonp | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型 jaxrs | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型-jdk8 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson 数据类型 Joda | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型乔达金钱 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型 json-org | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型-jsr310 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson数据类型-jsr353 | 2.13.1 |
| com.fasterxml.jackson.datatype | Jackson 数据类型 pcollections | 2.13.1 |
| com.fasterxml.jackson.jakarta.rs | Jackson-雅加达-RS-基地 | 2.13.1 |
| com.fasterxml.jackson.jakarta.rs | Jackson-雅加达-rs-cbor-provider | 2.13.1 |
| com.fasterxml.jackson.jakarta.rs | Jackson-雅加达-rs-json-provider | 2.13.1 |
| com.fasterxml.jackson.jakarta.rs | Jackson-雅加达-rs-smile-provider | 2.13.1 |
| com.fasterxml.jackson.jakarta.rs | Jackson-雅加达-rs-xml-provider | 2.13.1 |
| com.fasterxml.jackson.jakarta.rs | Jackson-雅加达-rs-yaml-provider | 2.13.1 |
| com.fasterxml.jackson.jaxrs | Jackson jaxrs 基地 | 2.13.1 |
| com.fasterxml.jackson.jaxrs | Jackson jaxrs-cbor-provider | 2.13.1 |
| com.fasterxml.jackson.jaxrs | Jackson jaxrs-json-provider | 2.13.1 |
| com.fasterxml.jackson.jaxrs | Jackson jaxrs 微笑提供者 | 2.13.1 |
| com.fasterxml.jackson.jaxrs | Jackson jaxrs-xml-provider | 2.13.1 |
| com.fasterxml.jackson.jaxrs | Jackson jaxrs-yaml-provider | 2.13.1 |
| com.fasterxml.jackson.jr | 小Jackson | 2.13.1 |
| com.fasterxml.jackson.jr | Jackson-jr-注释-支持 | 2.13.1 |
| com.fasterxml.jackson.jr | Jackson-jr-对象 | 2.13.1 |
| com.fasterxml.jackson.jr | Jackson-jr-retrofit2 | 2.13.1 |
| com.fasterxml.jackson.jr | 小Jackson街 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块加力 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块黑鸟 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块指南 | 2.13.1 |
| com.fasterxml.jackson.module | jackson-module-jakarta-xmlbind-annotations | 2.13.1 |
| com.fasterxml.jackson.module | Jackson 模块 jaxb 注释 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块 jsonSchema | 2.13.1 |
| com.fasterxml.jackson.module | Jackson 模块 kotlin | 2.13.1 |
| com.fasterxml.jackson.module | Jackson 模块 mrbean | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块无 ctor-deser | 2.13.1 |
| com.fasterxml.jackson.module | Jackson 模块 osgi | 2.13.1 |
| com.fasterxml.jackson.module | Jackson 模块参数名称 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson 模块参数 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块-scala_2.11 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块-scala_2.12 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块-scala_2.13 | 2.13.1 |
| com.fasterxml.jackson.module | Jackson模块-scala_3 | 2.13.1 |
| com.github.ben-manes.caffeine | 咖啡因 | 2.9.3 |
| com.github.ben-manes.caffeine | 番石榴 | 2.9.3 |
| com.github.ben-manes.caffeine | 缓存 | 2.9.3 |
| com.github.ben-manes.caffeine | 模拟器 | 2.9.3 |
| com.github.mxab.thymeleaf.extras | 百里香额外数据属性 | 2.0.1 |
| com.google.appengine | appengine-api-1.0-sdk | 93.9.1 |
| com.google.cloud | 云扳手-r2dbc | 1.1.0 |
| com.google.code.gson | 格森 | 2.8.9 |
| com.h2数据库 | 小时2 | 1.4.200 |
| com.hazelcast | 榛子 | 4.2.4 |
| com.hazelcast | hazelcast-hibernate52 | 2.2.1 |
| com.hazelcast | hazelcast-hibernate53 | 2.2.1 |
| com.hazelcast | 榛子泉 | 4.2.4 |
| com.ibm.db2 | 联合委员会 | 11.5.7.0 |
| com.jayway.jsonpath | json 路径 | 2.6.0 |
| com.jayway.jsonpath | json 路径断言 | 2.6.0 |
| com.microsoft.sqlserver | mssql-jdbc | 9.4.1.jre8 |
| com.oracle.database.ha | 昂斯 | 21.3.0.0 |
| com.oracle.database.ha | 简单粉丝 | 21.3.0.0 |
| com.oracle.database.jdbc | ojdbc11 | 21.3.0.0 |
| com.oracle.database.jdbc | ojdbc11-生产 | 21.3.0.0 |
| com.oracle.database.jdbc | ojdbc8 | 21.3.0.0 |
| com.oracle.database.jdbc | ojdbc8-生产 | 21.3.0.0 |
| com.oracle.database.jdbc | 相对强弱指数 | 21.3.0.0 |
| com.oracle.database.jdbc | UCP | 21.3.0.0 |
| com.oracle.database.jdbc | UCP11 | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc11-调试 | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc11-可观察性-调试 | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc11_g | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc11dms_g | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc8-调试 | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc8-可观察性-调试 | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc8_g | 21.3.0.0 |
| com.oracle.database.jdbc.debug | ojdbc8dms_g | 21.3.0.0 |
| com.oracle.database.nls | 奥莱18n | 21.3.0.0 |
| com.oracle.database.observability | 数据管理系统 | 21.3.0.0 |
| com.oracle.database.observability | ojdbc11-可观察性 | 21.3.0.0 |
| com.oracle.database.observability | ojdbc11dms | 21.3.0.0 |
| com.oracle.database.observability | ojdbc8-可观察性 | 21.3.0.0 |
| com.oracle.database.observability | ojdbc8dms | 21.3.0.0 |
| com.oracle.database.r2dbc | oracle-r2dbc | 0.1.0 |
| com.oracle.database.security | 甲骨文 | 21.3.0.0 |
| com.oracle.database.security | osdt_证书 | 21.3.0.0 |
| com.oracle.database.security | osdt_核心 | 21.3.0.0 |
| com.oracle.database.xml | 星数据库 | 21.3.0.0 |
| com.oracle.database.xml | xmlparserv2 | 21.3.0.0 |
| com.querydsl | 查询DSL-apt | 5.0.0 |
| com.querydsl | 查询DSL代码生成器 | 5.0.0 |
| com.querydsl | querydsl-codegen-utils | 5.0.0 |
| com.querydsl | 查询DSL集合 | 5.0.0 |
| com.querydsl | 查询DSL核心 | 5.0.0 |
| com.querydsl | querydsl-番石榴 | 5.0.0 |
| com.querydsl | querydsl-hibernate-搜索 | 5.0.0 |
| com.querydsl | 查询DSL-JDO | 5.0.0 |
| com.querydsl | 查询dsl-jpa | 5.0.0 |
| com.querydsl | querydsl-jpa-codegen | 5.0.0 |
| com.querydsl | querydsl-kotlin | 5.0.0 |
| com.querydsl | querydsl-kotlin-codegen | 5.0.0 |
| com.querydsl | querydsl-lucene3 | 5.0.0 |
| com.querydsl | querydsl-lucene4 | 5.0.0 |
| com.querydsl | 查询DSL-lucene5 | 5.0.0 |
| com.querydsl | 查询 dsl mongodb | 5.0.0 |
| com.querydsl | 查询DSL-scala | 5.0.0 |
| com.querydsl | 查询DSL-空间 | 5.0.0 |
| com.querydsl | 查询dsl-sql | 5.0.0 |
| com.querydsl | querydsl-sql-codegen | 5.0.0 |
| com.querydsl | querydsl-sql-空间 | 5.0.0 |
| com.querydsl | querydsl-sql-spring | 5.0.0 |
| com.rabbitmq | amqp 客户端 | 5.13.1 |
| com.rabbitmq | 流客户端 | 0.4.0 |
| com.samskivert | 胡须 | 1.15 |
| com.sendgrid | 发送网格java | 4.7.6 |
| com.squareup.okhttp3 | 日志拦截器 | 3.14.9 |
| com.squareup.okhttp3 | 模拟网络服务器 | 3.14.9 |
| com.squareup.okhttp3 | 奥克卷曲 | 3.14.9 |
| com.squareup.okhttp3 | 好的http | 3.14.9 |
| com.squareup.okhttp3 | okhttp-dnsoverhttps | 3.14.9 |
| com.squareup.okhttp3 | okhttp-sse | 3.14.9 |
| com.squareup.okhttp3 | okhttp-测试-支持 | 3.14.9 |
| com.squareup.okhttp3 | okhttp-tls | 3.14.9 |
| com.squareup.okhttp3 | okhttp-url连接 | 3.14.9 |
| com.sun.activation | 雅加达激活 | 1.2.2 |
| com.sun.mail | 雅加达邮件 | 1.6.7 |
| com.sun.xml.messaging.saaj | 萨吉布尔 | 1.5.3 |
| com.unboundid | unboundid-ldapsdk | 4.0.14 |
| zaxxer 网站 | 光CP | 4.0.3 |
| 公共编解码器 | 公共编解码器 | 1.15 |
| 公共池 | 公共池 | 1.6 |
| 去flapdoodle.embed | de.flapdoodle.embed.mongo | 3.0.0 |
| 开发者未来 | r2dbc-mysql | 0.8.2.发布 |
| io.dropwizard.metrics | 指标注释 | 4.2.7 |
| io.dropwizard.metrics | 指标-咖啡因 | 4.2.7 |
| io.dropwizard.metrics | 指标-咖啡因3 | 4.2.7 |
| io.dropwizard.metrics | 指标收集 | 4.2.7 |
| io.dropwizard.metrics | 指标核心 | 4.2.7 |
| io.dropwizard.metrics | 指标-ehcache | 4.2.7 |
| io.dropwizard.metrics | 度量石墨 | 4.2.7 |
| io.dropwizard.metrics | 指标健康检查 | 4.2.7 |
| io.dropwizard.metrics | 指标-httpasyncclient | 4.2.7 |
| io.dropwizard.metrics | 指标-httpclient | 4.2.7 |
| io.dropwizard.metrics | 指标-httpclient5 | 4.2.7 |
| io.dropwizard.metrics | 指标-jakarta-servlet | 4.2.7 |
| io.dropwizard.metrics | 指标-jakarta-servlet | 4.2.7 |
| io.dropwizard.metrics | 指标-jcache | 4.2.7 |
| io.dropwizard.metrics | 指标-jdbi | 4.2.7 |
| io.dropwizard.metrics | 指标-jdbi3 | 4.2.7 |
| io.dropwizard.metrics | 指标球衣2 | 4.2.7 |
| io.dropwizard.metrics | 指标球衣3 | 4.2.7 |
| io.dropwizard.metrics | 指标-jetty10 | 4.2.7 |
| io.dropwizard.metrics | 指标-jetty11 | 4.2.7 |
| io.dropwizard.metrics | 指标-jetty9 | 4.2.7 |
| io.dropwizard.metrics | 指标-jmx | 4.2.7 |
| io.dropwizard.metrics | 指标-json | 4.2.7 |
| io.dropwizard.metrics | 指标-jvm | 4.2.7 |
| io.dropwizard.metrics | 指标-log4j2 | 4.2.7 |
| io.dropwizard.metrics | 指标-logback | 4.2.7 |
| io.dropwizard.metrics | 指标 servlet | 4.2.7 |
| io.dropwizard.metrics | 指标 servlet | 4.2.7 |
| io.生菜 | 生菜芯 | 6.1.6.发布 |
| io.千分尺 | 千分尺芯 | 1.8.2 |
| io.千分尺 | 千分尺-球衣2 | 1.8.2 |
| io.千分尺 | 千分尺注册-appoptics | 1.8.2 |
| io.千分尺 | 千分尺注册表图集 | 1.8.2 |
| io.千分尺 | 微米-注册表-azure-监视器 | 1.8.2 |
| io.千分尺 | 微米-注册表-cloudwatch | 1.8.2 |
| io.千分尺 | 微米-注册表-cloudwatch2 | 1.8.2 |
| io.千分尺 | 千分尺注册表数据狗 | 1.8.2 |
| io.千分尺 | 微米注册-dynatrace | 1.8.2 |
| io.千分尺 | 测微计-注册-弹性 | 1.8.2 |
| io.千分尺 | 测微计登记神经节 | 1.8.2 |
| io.千分尺 | 千分尺记录石墨 | 1.8.2 |
| io.千分尺 | 微米-注册-健康 | 1.8.2 |
| io.千分尺 | 千分尺注册-humio | 1.8.2 |
| io.千分尺 | 千分尺登记流入 | 1.8.2 |
| io.千分尺 | 千分尺注册表-jmx | 1.8.2 |
| io.千分尺 | 千分尺注册-kairos | 1.8.2 |
| io.千分尺 | 千分尺注册新遗迹 | 1.8.2 |
| io.千分尺 | Micrometer-注册表-opentsdb | 1.8.2 |
| io.千分尺 | 微米-注册-普罗米修斯 | 1.8.2 |
| io.千分尺 | 千分尺注册-signalfx | 1.8.2 |
| io.千分尺 | 微米注册表 stackdriver | 1.8.2 |
| io.千分尺 | 千分尺注册统计 | 1.8.2 |
| io.千分尺 | 测微计配准波前 | 1.8.2 |
| io.千分尺 | 千分尺测试 | 1.8.2 |
| 网络 | 网络全部 | 4.1.73.最终 |
| 网络 | 网络缓冲区 | 4.1.73.最终 |
| 网络 | Netty编解码器 | 4.1.73.最终 |
| 网络 | Netty 编解码器 DNS | 4.1.73.最终 |
| 网络 | netty 编解码器 haproxy | 4.1.73.最终 |
| 网络 | netty 编解码器-http | 4.1.73.最终 |
| 网络 | netty 编解码器-http2 | 4.1.73.最终 |
| 网络 | Netty 编解码器 Memcache | 4.1.73.最终 |
| 网络 | Netty 编解码器 mqtt | 4.1.73.最终 |
| 网络 | Netty 编解码器 Redis | 4.1.73.最终 |
| 网络 | netty 编解码器-smtp | 4.1.73.最终 |
| 网络 | Netty 编解码器袜子 | 4.1.73.最终 |
| 网络 | Netty 编解码器 Stomp | 4.1.73.最终 |
| 网络 | netty 编解码器 xml | 4.1.73.最终 |
| 网络 | 网络通用 | 4.1.73.最终 |
| 网络 | netty 开发工具 | 4.1.73.最终 |
| 网络 | Netty 示例 | 4.1.73.最终 |
| 网络 | Netty 处理程序 | 4.1.73.最终 |
| 网络 | Netty 处理程序代理 | 4.1.73.最终 |
| 网络 | Netty 解析器 | 4.1.73.最终 |
| 网络 | netty 解析器 dns | 4.1.73.最终 |
| 网络 | netty 解析器 dns 类-macos | 4.1.73.最终 |
| 网络 | netty 解析器 dns-native-macos | 4.1.73.最终 |
| 网络 | 网络化 | 2.0.46.最终版 |
| 网络 | netty-tcnative-boringssl-静态 | 2.0.46.最终版 |
| 网络 | Netty-tnative-类 | 2.0.46.最终版 |
| 网络 | 网络传输 | 4.1.73.最终 |
| 网络 | Netty 传输类 epoll | 4.1.73.最终 |
| 网络 | Netty 传输类 kqueue | 4.1.73.最终 |
| 网络 | Netty 传输本机 epoll | 4.1.73.最终 |
| 网络 | Netty 传输本机 kqueue | 4.1.73.最终 |
| 网络 | netty-transport-native-unix-常见 | 4.1.73.最终 |
| 网络 | netty-传输-rxtx | 4.1.73.最终 |
| 网络 | netty 传输 sctp | 4.1.73.最终 |
| 网络 | netty 传输 udt | 4.1.73.最终 |
| io.projectreactor | 反应堆堆芯 | 3.4.14 |
| io.projectreactor | 反应堆测试 | 3.4.14 |
| io.projectreactor | 反应堆工具 | 3.4.14 |
| io.projectreactor.addons | 反应器适配器 | 3.4.6 |
| io.projectreactor.addons | 反应堆额外 | 3.4.6 |
| io.projectreactor.addons | 反应池 | 0.2.7 |
| io.projectreactor.kafka | 反应堆卡夫卡 | 1.3.9 |
| io.projectreactor.kotlin | reactor-kotlin-扩展 | 1.1.5 |
| io.projectreactor.netty | 反应堆网络 | 1.0.15 |
| io.projectreactor.netty | 反应堆网络核心 | 1.0.15 |
| io.projectreactor.netty | reactor-netty-http | 1.0.15 |
| io.projectreactor.netty | reactor-netty-http-brave | 1.0.15 |
| io.projectreactor.rabbitmq | reactor-rabbitmq | 1.5.4 |
| io.普罗米修斯 | 简单客户端 | 0.12.0 |
| io.普罗米修斯 | 简单客户端_咖啡因 | 0.12.0 |
| io.普罗米修斯 | 简单客户端_普通 | 0.12.0 |
| io.普罗米修斯 | simpleclient_dropwizard | 0.12.0 |
| io.普罗米修斯 | simpleclient_graphite_bridge | 0.12.0 |
| io.普罗米修斯 | 简单客户端_番石榴 | 0.12.0 |
| io.普罗米修斯 | simpleclient_hibernate | 0.12.0 |
| io.普罗米修斯 | 简单客户端_热点 | 0.12.0 |
| io.普罗米修斯 | 简单客户端_http服务器 | 0.12.0 |
| io.普罗米修斯 | 简单客户端码头 | 0.12.0 |
| io.普罗米修斯 | simpleclient_jetty_jdk8 | 0.12.0 |
| io.普罗米修斯 | 简单客户端_log4j | 0.12.0 |
| io.普罗米修斯 | 简单客户端_log4j2 | 0.12.0 |
| io.普罗米修斯 | 简单客户端_logback | 0.12.0 |
| io.普罗米修斯 | simpleclient_pushgateway | 0.12.0 |
| io.普罗米修斯 | 简单客户端_servlet | 0.12.0 |
| io.普罗米修斯 | simpleclient_servlet_jakarta | 0.12.0 |
| io.普罗米修斯 | simpleclient_spring_boot | 0.12.0 |
| io.普罗米修斯 | simpleclient_spring_web | 0.12.0 |
| io.普罗米修斯 | simpleclient_tracer_otel | 0.12.0 |
| io.普罗米修斯 | simpleclient_tracer_otel_agent | 0.12.0 |
| io.普罗米修斯 | 简单客户端_vertx | 0.12.0 |
| io.r2dbc | r2dbc-h2 | 0.8.5.发布 |
| io.r2dbc | r2dbc-mssql | 0.8.8.发布 |
| io.r2dbc | r2dbc 池 | 0.8.8.发布 |
| io.r2dbc | r2dbc-postgresql | 0.8.11.发布 |
| io.r2dbc | r2dbc 代理 | 0.8.8.发布 |
| io.r2dbc | r2dbc-spi | 0.8.6.发布 |
| io.reactivex | rxjava | 1.3.8 |
| io.reactivex | rxjava-反应流 | 1.2.1 |
| io.reactivex.rxjava2 | rxjava | 2.2.21 |
| io.放心 | json 路径 | 4.4.0 |
| io.放心 | json 模式验证器 | 4.4.0 |
| io.放心 | 放心 | 4.4.0 |
| io.放心 | scala 支持 | 4.4.0 |
| io.放心 | Spring 模拟 MVC | 4.4.0 |
| io.放心 | spring-web-测试-客户端 | 4.4.0 |
| io.放心 | xml路径 | 4.4.0 |
| io.rsocket | rsocket-核心 | 1.1.1 |
| io.rsocket | rsocket 负载均衡器 | 1.1.1 |
| io.rsocket | 套筒千分尺 | 1.1.1 |
| io.rsocket | rsocket测试 | 1.1.1 |
| io.rsocket | rsocket 传输本地 | 1.1.1 |
| io.rsocket | rsocket-传输-netty | 1.1.1 |
| io.spring.gradle | 依赖管理插件 | 1.0.11.发布 |
| io.undertow | 下流核心 | 2.2.14.决赛 |
| io.undertow | undertow-servlet | 2.2.14.决赛 |
| io.undertow | undertow-websockets-jsr | 2.2.14.决赛 |
| 雅加达激活 | jakarta.activation-api | 1.2.2 |
| jakarta.annotation | jakarta.annotation-api | 1.3.5 |
| 雅加达.jms | jakarta.jms-api | 2.0.3 |
| 雅加达.json | jakarta.json-api | 1.1.6 |
| 雅加达.json.bind | jakarta.json.bind-api | 1.0.2 |
| 雅加达邮件 | jakarta.mail-api | 1.6.7 |
| 雅加达.management.j2ee | jakarta.management.j2ee-api | 1.1.4 |
| 雅加达.坚持 | jakarta.persistence-api | 2.2.3 |
| 雅加达servlet | jakarta.servlet-api | 4.0.4 |
| 雅加达.servlet.jsp.jstl | jakarta.servlet.jsp.jstl-api | 1.2.7 |
| 雅加达交易 | jakarta.transaction-api | 1.3.3 |
| 雅加达验证 | jakarta.validation-api | 2.0.2 |
| 雅加达.websocket | jakarta.websocket-api | 1.1.2 |
| 雅加达.ws.rs | 雅加达.ws.rs-api | 2.1.6 |
| 雅加达.xml.bind | jakarta.xml.bind-api | 2.3.3 |
| 雅加达.xml.soap | jakarta.xml.soap-api | 1.4.2 |
| 雅加达.xml.ws | jakarta.xml.ws-api | 2.3.3 |
| javax.activation | javax.activation-api | 1.2.0 |
| javax.annotation | javax.annotation-api | 1.3.2 |
| javax.cache | 缓存API | 1.1.1 |
| javax.jms | javax.jms-api | 2.0.1 |
| javax.json | javax.json-api | 1.1.4 |
| javax.json.bind | javax.json.bind-api | 1.0 |
| javax.mail | javax.mail-api | 1.6.2 |
| javax.money | 货币API | 1.1 |
| javax.持久性 | javax.persistence-api | 2.2 |
| javax.servlet | javax.servlet-api | 4.0.1 |
| javax.servlet | 杰斯特尔 | 1.2 |
| javax.transaction | javax.transaction-api | 1.3 |
| javax.validation | 验证API | 2.0.1.最终版 |
| javax.websocket | javax.websocket-api | 1.1 |
| javax.xml.bind | jaxb API | 2.3.1 |
| javax.xml.ws | jaxws API | 2.3.1 |
| 贾克森 | 贾克森 | 1.2.0 |
| 朱尼特 | 朱尼特 | 4.13.2 |
| mysql | mysql-连接器-java | 8.0.28 |
| 网络字节好友 | 字节伙伴 | 1.11.22 |
| 网络字节好友 | 字节好友代理 | 1.11.22 |
| 网络小开发 | json-智能 | 2.4.7 |
| 网络SF缓存 | 高速缓存 | 2.10.9.2 |
| net.sourceforge.htmlunit | html单元 | 2.54.0 |
| net.sourceforge.jtds | 联合运输系统 | 1.3.1 |
| net.sourceforge.nekohtml | 内科HTML | 1.9.22 |
| nz.net.ultraq.thymeleaf | thymeleaf 布局方言 | 3.0.0 |
| org.apache.activemq | activemq-amqp | 5.16.3 |
| org.apache.activemq | activemq 蓝图 | 5.16.3 |
| org.apache.activemq | ActiveMQ代理 | 5.16.3 |
| org.apache.activemq | activemq-Camel | 5.16.3 |
| org.apache.activemq | activemq 客户端 | 5.16.3 |
| org.apache.activemq | ActiveMQ 控制台 | 5.16.3 |
| org.apache.activemq | activemq-http | 5.16.3 |
| org.apache.activemq | activemq-jaas | 5.16.3 |
| org.apache.activemq | activemq-jdbc-存储 | 5.16.3 |
| org.apache.activemq | activemq-jms-池 | 5.16.3 |
| org.apache.activemq | activemq-kahadb-商店 | 5.16.3 |
| org.apache.activemq | ActiveMQ 卡拉夫 | 5.16.3 |
| org.apache.activemq | activemq-leveldb-存储 | 5.16.3 |
| org.apache.activemq | activemq-log4j-appender | 5.16.3 |
| org.apache.activemq | activemq-mqtt | 5.16.3 |
| org.apache.activemq | activemq-openwire-生成器 | 5.16.3 |
| org.apache.activemq | activemq-openwire-旧版 | 5.16.3 |
| org.apache.activemq | activemq-osgi | 5.16.3 |
| org.apache.activemq | activemq-分区 | 5.16.3 |
| org.apache.activemq | 活动MQ池 | 5.16.3 |
| org.apache.activemq | ActiveMQ-RA | 5.16.3 |
| org.apache.activemq | activemq 运行 | 5.16.3 |
| org.apache.activemq | activemq 运行时配置 | 5.16.3 |
| org.apache.activemq | activemq-shiro | 5.16.3 |
| org.apache.activemq | activemq-spring | 5.16.3 |
| org.apache.activemq | activemq-stomp | 5.16.3 |
| org.apache.activemq | ActiveMQ 网络 | 5.16.3 |
| org.apache.activemq | artemis-amqp-协议 | 2.19.0 |
| org.apache.activemq | 阿耳忒弥斯康芒斯 | 2.19.0 |
| org.apache.activemq | artemis 核心客户端 | 2.19.0 |
| org.apache.activemq | artemis-jms-客户端 | 2.19.0 |
| org.apache.activemq | artemis-jms-服务器 | 2.19.0 |
| org.apache.activemq | 阿耳忒弥斯杂志 | 2.19.0 |
| org.apache.activemq | artemis-选择器 | 2.19.0 |
| org.apache.activemq | artemis 服务器 | 2.19.0 |
| org.apache.activemq | Artemis 服务扩展 | 2.19.0 |
| org.apache.commons | 公共 dbcp2 | 2.9.0 |
| org.apache.commons | 公共语言3 | 3.12.0 |
| org.apache.commons | 公共池2 | 2.11.1 |
| org.apache.derby | 德比 | 10.14.2.0 |
| org.apache.derby | 德比客户 | 10.14.2.0 |
| org.apache.httpcomponents | 流利-hc | 4.5.13 |
| org.apache.httpcomponents | http异步客户端 | 4.1.5 |
| org.apache.httpcomponents | http客户端 | 4.5.13 |
| org.apache.httpcomponents | httpclient 缓存 | 4.5.13 |
| org.apache.httpcomponents | httpclient-osgi | 4.5.13 |
| org.apache.httpcomponents | httpclient-win | 4.5.13 |
| org.apache.httpcomponents | http核心 | 4.4.15 |
| org.apache.httpcomponents | httpcore-nio | 4.4.15 |
| org.apache.httpcomponents | httpmime | 4.5.13 |
| org.apache.httpcomponents.client5 | http客户端5 | 5.1.2 |
| org.apache.httpcomponents.client5 | httpclient5-缓存 | 5.1.2 |
| org.apache.httpcomponents.client5 | httpclient5 流利 | 5.1.2 |
| org.apache.httpcomponents.client5 | httpclient5-win | 5.1.2 |
| org.apache.httpcomponents.core5 | httpcore5 | 5.1.3 |
| org.apache.httpcomponents.core5 | httpcore5-h2 | 5.1.3 |
| org.apache.httpcomponents.core5 | httpcore5-反应式 | 5.1.3 |
| org.apache.johnzon | 约翰森核心 | 1.2.15 |
| org.apache.johnzon | 约翰松-贾克斯 | 1.2.15 |
| org.apache.johnzon | 约翰森-jsonb | 1.2.15 |
| org.apache.johnzon | johnzon-jsonb-extras | 1.2.15 |
| org.apache.johnzon | johnzon-jsonschema | 1.2.15 |
| org.apache.johnzon | 约翰森映射器 | 1.2.15 |
| org.apache.johnzon | johnzon-websocket | 1.2.15 |
| org.apache.kafka | 连接API | 3.0.0 |
| org.apache.kafka | 连接基本身份验证扩展 | 3.0.0 |
| org.apache.kafka | 连接文件 | 3.0.0 |
| org.apache.kafka | 连接 json | 3.0.0 |
| org.apache.kafka | 连接运行时 | 3.0.0 |
| org.apache.kafka | 连接变换 | 3.0.0 |
| org.apache.kafka | 卡夫卡客户端 | 3.0.0 |
| org.apache.kafka | kafka-log4j-appender | 3.0.0 |
| org.apache.kafka | Kafka 元数据 | 3.0.0 |
| org.apache.kafka | 卡夫卡流 | 3.0.0 |
| org.apache.kafka | 卡夫卡流-scala_2.12 | 3.0.0 |
| org.apache.kafka | 卡夫卡流-scala_2.13 | 3.0.0 |
| org.apache.kafka | kafka-streams-测试-utils | 3.0.0 |
| org.apache.kafka | 卡夫卡工具 | 3.0.0 |
| org.apache.kafka | 卡夫卡_2.12 | 3.0.0 |
| org.apache.kafka | 卡夫卡_2.13 | 3.0.0 |
| org.apache.logging.log4j | log4j-1.2-api | 2.17.1 |
| org.apache.logging.log4j | log4j-api | 2.17.1 |
| org.apache.logging.log4j | log4j-应用程序服务器 | 2.17.1 |
| org.apache.logging.log4j | log4j-cassandra | 2.17.1 |
| org.apache.logging.log4j | log4j-核心 | 2.17.1 |
| org.apache.logging.log4j | log4j-couchdb | 2.17.1 |
| org.apache.logging.log4j | log4j-docker | 2.17.1 |
| org.apache.logging.log4j | log4j-flume-ng | 2.17.1 |
| org.apache.logging.log4j | log4j-iostreams | 2.17.1 |
| org.apache.logging.log4j | log4j-jcl | 2.17.1 |
| org.apache.logging.log4j | log4j-jmx-gui | 2.17.1 |
| org.apache.logging.log4j | log4j-jpa | 2.17.1 |
| org.apache.logging.log4j | log4j-jpl | 2.17.1 |
| org.apache.logging.log4j | log4j-7 月 | 2.17.1 |
| org.apache.logging.log4j | log4j-kubernetes | 2.17.1 |
| org.apache.logging.log4j | log4j-布局模板-json | 2.17.1 |
| org.apache.logging.log4j | log4j-liquibase | 2.17.1 |
| org.apache.logging.log4j | log4j-mongodb3 | 2.17.1 |
| org.apache.logging.log4j | log4j-mongodb4 | 2.17.1 |
| org.apache.logging.log4j | log4j-slf4j-impl | 2.17.1 |
| org.apache.logging.log4j | log4j-slf4j18-impl | 2.17.1 |
| org.apache.logging.log4j | log4j-spring-启动 | 2.17.1 |
| org.apache.logging.log4j | log4j-spring-cloud-config-客户端 | 2.17.1 |
| org.apache.logging.log4j | log4j-标签库 | 2.17.1 |
| org.apache.logging.log4j | log4j 到 slf4j | 2.17.1 |
| org.apache.logging.log4j | log4j-web | 2.17.1 |
| org.apache.solr | solr-分析-额外 | 8.8.2 |
| org.apache.solr | solr-分析 | 8.8.2 |
| org.apache.solr | 太阳能电池 | 8.8.2 |
| org.apache.solr | solr核心 | 8.8.2 |
| org.apache.solr | solr-数据导入处理程序 | 8.8.2 |
| org.apache.solr | solr-数据导入处理程序-额外 | 8.8.2 |
| org.apache.solr | solr-langid | 8.8.2 |
| org.apache.solr | solr-ltr | 8.8.2 |
| org.apache.solr | solr-solrj | 8.8.2 |
| org.apache.solr | solr-测试框架 | 8.8.2 |
| org.apache.solr | 求解速度 | 8.8.2 |
| org.apache.tomcat | tomcat-注释-api | 9.0.56 |
| org.apache.tomcat | Tomcat-jdbc | 9.0.56 |
| org.apache.tomcat | tomcat-jsp-api | 9.0.56 |
| org.apache.tomcat.embed | tomcat 嵌入核心 | 9.0.56 |
| org.apache.tomcat.embed | tomcat-嵌入-el | 9.0.56 |
| org.apache.tomcat.embed | tomcat-嵌入-jasper | 9.0.56 |
| org.apache.tomcat.embed | tomcat-嵌入-websocket | 9.0.56 |
| org.aspectj | 方面 | 1.9.7 |
| org.aspectj | 方面工具 | 1.9.7 |
| org.aspectj | 方面编织者 | 1.9.7 |
| org.assertj | 断言核心 | 3.21.0 |
| org.awaitility | 等待性 | 4.1.1 |
| org.awaitility | 等待-groovy | 4.1.1 |
| org.awaitility | 等待性-kotlin | 4.1.1 |
| org.awaitility | 等待性-scala | 4.1.1 |
| org.codehaus.groovy | 时髦的 | 3.0.9 |
| org.codehaus.groovy | 常规蚂蚁 | 3.0.9 |
| org.codehaus.groovy | groovy-astbuilder | 3.0.9 |
| org.codehaus.groovy | groovy-bsf | 3.0.9 |
| org.codehaus.groovy | groovy cli 公共资源 | 3.0.9 |
| org.codehaus.groovy | groovy-cli-picocli | 3.0.9 |
| org.codehaus.groovy | groovy 控制台 | 3.0.9 |
| org.codehaus.groovy | groovy 日期时间 | 3.0.9 |
| org.codehaus.groovy | groovy-dateutil | 3.0.9 |
| org.codehaus.groovy | groovy 文档生成器 | 3.0.9 |
| org.codehaus.groovy | groovy-groovydoc | 3.0.9 |
| org.codehaus.groovy | groovy-groovysh | 3.0.9 |
| org.codehaus.groovy | groovy-jaxb | 3.0.9 |
| org.codehaus.groovy | groovy-jmx | 3.0.9 |
| org.codehaus.groovy | groovy-json | 3.0.9 |
| org.codehaus.groovy | groovy-jsr223 | 3.0.9 |
| org.codehaus.groovy | groovy 宏 | 3.0.9 |
| org.codehaus.groovy | groovy-nio | 3.0.9 |
| org.codehaus.groovy | groovy-servlet | 3.0.9 |
| org.codehaus.groovy | groovy sql | 3.0.9 |
| org.codehaus.groovy | 绝妙的摇摆 | 3.0.9 |
| org.codehaus.groovy | groovy 模板 | 3.0.9 |
| org.codehaus.groovy | 常规测试 | 3.0.9 |
| org.codehaus.groovy | groovy-测试-junit5 | 3.0.9 |
| org.codehaus.groovy | groovy测试 | 3.0.9 |
| org.codehaus.groovy | groovy-xml | 3.0.9 |
| org.codehaus.groovy | groovy-yaml | 3.0.9 |
| org.codehaus.janino | 公共编译器 | 3.1.6 |
| org.codehaus.janino | 公共编译器jdk | 3.1.6 |
| org.codehaus.janino | 贾尼诺 | 3.1.6 |
| org.eclipse.jetty | apache-jsp | 9.4.44.v20210927 |
| org.eclipse.jetty | apache-jstl | 9.4.44.v20210927 |
| org.eclipse.jetty | Infinispan-常见 | 9.4.44.v20210927 |
| org.eclipse.jetty | infinispan 嵌入式查询 | 9.4.44.v20210927 |
| org.eclipse.jetty | infinispan 远程查询 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-conscrypt-客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-conscrypt-服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-java-客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-java-服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-openjdk8-客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-openjdk8-服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-alpn-服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头注释 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头蚂蚁 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头延续 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头部署 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头分布 | 9.4.44.v20210927 |
| org.eclipse.jetty | 杰蒂·哈泽尔卡斯特 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头之家 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-http | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-http-spi | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头io | 9.4.44.v20210927 |
| org.eclipse.jetty | 杰蒂贾斯 | 9.4.44.v20210927 |
| org.eclipse.jetty | 贾斯皮码头 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头 jmx | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头-jndi | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-nosql | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头-openid | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头+ | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头代理 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头快速入门 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-reactive-httpclient | 1.1.10 |
| org.eclipse.jetty | 码头重写 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头安全 | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-servlet | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty servlet | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头泉 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-unixsocket | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头工具 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty-util-ajax | 9.4.44.v20210927 |
| org.eclipse.jetty | 码头网络应用程序 | 9.4.44.v20210927 |
| org.eclipse.jetty | jetty xml | 9.4.44.v20210927 |
| org.eclipse.jetty.fcgi | fcgi-客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty.fcgi | fcgi服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty.gcloud | jetty-gcloud-会话管理器 | 9.4.44.v20210927 |
| org.eclipse.jetty.http2 | http2-客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty.http2 | http2-通用 | 9.4.44.v20210927 |
| org.eclipse.jetty.http2 | http2-hpack | 9.4.44.v20210927 |
| org.eclipse.jetty.http2 | http2-http-客户端传输 | 9.4.44.v20210927 |
| org.eclipse.jetty.http2 | http2-服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty.memcached | jetty-memcached-会话 | 9.4.44.v20210927 |
| org.eclipse.jetty.orbit | javax.servlet.jsp | 2.2.0.v201112011158 |
| org.eclipse.jetty.osgi | jetty-http服务 | 9.4.44.v20210927 |
| org.eclipse.jetty.osgi | 码头 osgi 启动 | 9.4.44.v20210927 |
| org.eclipse.jetty.osgi | jetty-osgi-boot-jsp | 9.4.44.v20210927 |
| org.eclipse.jetty.osgi | jetty-osgi-boot-warurl | 9.4.44.v20210927 |
| org.eclipse.jetty.websocket | javax-websocket-client-impl | 9.4.44.v20210927 |
| org.eclipse.jetty.websocket | javax-websocket-server-impl | 9.4.44.v20210927 |
| org.eclipse.jetty.websocket | websocket-api | 9.4.44.v20210927 |
| org.eclipse.jetty.websocket | websocket 客户端 | 9.4.44.v20210927 |
| org.eclipse.jetty.websocket | websocket-通用 | 9.4.44.v20210927 |
| org.eclipse.jetty.websocket | websocket 服务器 | 9.4.44.v20210927 |
| org.eclipse.jetty.websocket | websocket-servlet | 9.4.44.v20210927 |
| org.ehcache | 高速缓存 | 3.9.9 |
| org.ehcache | ehcache集群 | 3.9.9 |
| org.ehcache | ehcache-事务 | 3.9.9 |
| org.elasticsearch | 弹性搜索 | 7.15.2 |
| org.elasticsearch.client | 弹性搜索休息客户端 | 7.15.2 |
| org.elasticsearch.client | 弹性搜索休息客户端嗅探器 | 7.15.2 |
| org.elasticsearch.client | 弹性搜索休息高级客户端 | 7.15.2 |
| org.elasticsearch.client | 运输 | 7.15.2 |
| org.elasticsearch.distribution.integ-test-zip | 弹性搜索 | 7.15.2 |
| org.elasticsearch.plugin | 传输 netty4 客户端 | 7.15.2 |
| org.firebirdsql.jdbc | 松鸦鸟 | 4.0.5.java8 |
| org.firebirdsql.jdbc | jaybird-jdk18 | 4.0.5.java8 |
| org.flywaydb | 飞路核心 | 8.0.5 |
| org.freemarker | 自由标记 | 2.3.31 |
| org.glassfish | 雅加达网 | 3.0.4 |
| org.glassfish.jaxb | 代码模型 | 2.3.5 |
| org.glassfish.jaxb | 代码模型注释编译器 | 2.3.5 |
| org.glassfish.jaxb | jaxb-jxc | 2.3.5 |
| org.glassfish.jaxb | jaxb 运行时 | 2.3.5 |
| org.glassfish.jaxb | jaxb-xjc | 2.3.5 |
| org.glassfish.jaxb | TXW2 | 2.3.5 |
| org.glassfish.jaxb | txwc2 | 2.3.5 |
| org.glassfish.jaxb | xsom | 2.3.5 |
| org.glassfish.jersey.bundles | 贾克斯里 | 2.35 |
| org.glassfish.jersey.connectors | 泽西岛 apache 连接器 | 2.35 |
| org.glassfish.jersey.connectors | 泽西灰熊连接器 | 2.35 |
| org.glassfish.jersey.connectors | 泽西岛 Helidon 连接器 | 2.35 |
| org.glassfish.jersey.connectors | 泽西 jdk 连接器 | 2.35 |
| org.glassfish.jersey.connectors | 泽西岛码头连接器 | 2.35 |
| org.glassfish.jersey.connectors | 泽西网络连接器 | 2.35 |
| org.glassfish.jersey.containers | 球衣容器-grizzly2-http | 2.35 |
| org.glassfish.jersey.containers | 球衣容器-grizzly2-servlet | 2.35 |
| org.glassfish.jersey.containers | 球衣容器-jdk-http | 2.35 |
| org.glassfish.jersey.containers | 球衣容器-jetty-http | 2.35 |
| org.glassfish.jersey.containers | 泽西容器码头 servlet | 2.35 |
| org.glassfish.jersey.containers | 球衣容器-netty-http | 2.35 |
| org.glassfish.jersey.containers | 球衣容器 servlet | 2.35 |
| org.glassfish.jersey.containers | 球衣容器 servlet 核心 | 2.35 |
| org.glassfish.jersey.containers | 球衣容器简单-http | 2.35 |
| org.glassfish.jersey.containers.glassfish | 泽西岛-GF-EJB | 2.35 |
| org.glassfish.jersey.core | 泽西岛客户 | 2.35 |
| org.glassfish.jersey.core | 泽西岛通用 | 2.35 |
| org.glassfish.jersey.core | 球衣服务器 | 2.35 |
| org.glassfish.jersey.ext | 泽西岛 bean 验证 | 2.35 |
| org.glassfish.jersey.ext | 球衣声明性链接 | 2.35 |
| org.glassfish.jersey.ext | 球衣实体过滤 | 2.35 |
| org.glassfish.jersey.ext | 泽西岛元服务 | 2.35 |
| org.glassfish.jersey.ext | 泽西岛MVC | 2.35 |
| org.glassfish.jersey.ext | jersey-mvc-bean 验证 | 2.35 |
| org.glassfish.jersey.ext | 球衣-MVC-freemarker | 2.35 |
| org.glassfish.jersey.ext | 球衣-MVC-jsp | 2.35 |
| org.glassfish.jersey.ext | 泽西岛 MVC 胡子 | 2.35 |
| org.glassfish.jersey.ext | 泽西岛代理客户端 | 2.35 |
| org.glassfish.jersey.ext | 泽西岛 servlet 可移植性 | 2.35 |
| org.glassfish.jersey.ext | 泽西春季4 | 2.35 |
| org.glassfish.jersey.ext | 泽西春季5 | 2.35 |
| org.glassfish.jersey.ext | 泽西-瓦德尔-多克莱特 | 2.35 |
| org.glassfish.jersey.ext.cdi | 泽西岛-CDI-RS-注入 | 2.35 |
| org.glassfish.jersey.ext.cdi | 泽西岛-CDI1x | 2.35 |
| org.glassfish.jersey.ext.cdi | 球衣-CDI1X-禁令-自定义-HK2-绑定 | 2.35 |
| org.glassfish.jersey.ext.cdi | 泽西岛-cdi1x-servlet | 2.35 |
| org.glassfish.jersey.ext.cdi | 泽西岛-CDI1x-交易 | 2.35 |
| org.glassfish.jersey.ext.cdi | j |