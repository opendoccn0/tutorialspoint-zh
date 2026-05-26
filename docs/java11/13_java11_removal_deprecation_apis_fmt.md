# Java 11 - 删除/弃用的 API

Java 11 删除了选定的已弃用的 API。以下是已删除的 API 的列表。

## Java EE 和 CORBA

以下已弃用的 Java EE 和 CORBA 已从 Java 11 版本中删除。

*   用于基于 XML 的 Web 服务的 Java API (`java.xml.ws`)
*   XML 绑定的 Java 体系结构 (`java.xml.bind`)
*   JavaBeans 激活框架 (`java.activation`)
*   常用注解 (`java.xml.ws.annotation`)
*   通用对象请求代理架构 (`java.corba`)
*   JavaTransaction API (`java.transaction`)

这些 API 可作为第三方网站的独立版本使用。

## JMC 和 JavaFX

*   `JDK Mission Control (JMC)` 已从标准 JDK 中删除。它可以单独下载。
*   `JavaFX` 也从标准 JDK 中删除。它可以作为单独的模块进行下载。

## 已弃用的模块

*   `Nashorn JavaScript` 引擎和 `JJS` 工具已弃用。
*   JAR 文件的 `Pack200` 压缩方案已弃用。