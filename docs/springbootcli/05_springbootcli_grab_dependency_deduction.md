# “抢”依赖性扣除

* * *

标准 Groovy 代码库包含**@Grab**注释，以便可以声明对第三方库的依赖关系。使用 @Grab 注释，Grape Dependency Manager 以与 Maven/Gradle 类似的方式下载 jar，无需任何构建工具。Spring Boot 尝试根据代码推断所需的库。例如，使用@RestController告诉我们要获取“Tomcat”和“Spring MVC”库。

## 获取提示

下表详细介绍了 Spring Boot 用于下载第三方库的提示 -

| 先生。 | 下载/链接的提示和依赖性 |
| 1 | **JdbcTemplate、NamedParameterJdbcTemplate、数据源**JDBC应用程序 |
| 2 | **@EnableJms**JMS应用 |
| 3 | **@启用缓存**缓存抽象 |
| 4 | **@测试**联合单元 |
| 5 | **@EnableRabbit**RabbitMQ |
| 6 | **@EnableReactor**反应堆项目 |
| 7 | **扩展规范**斯波克测试 |
| 8 | **@EnableBatchProcessing**春季批次 |
| 9 | **@MessageEndpoint、@EnableIntegrationPatterns**弹簧集成 |
| 10 | **@EnableDeviceResolver**春季手机 |
| 11 | **@Controller、@RestController、@EnableWebMvc**Spring MVC + 嵌入式Tomcat |
| 12 | **@EnableWebSecurity**春季安全 |
| 13 | **@启用事务管理**Spring事务管理 |