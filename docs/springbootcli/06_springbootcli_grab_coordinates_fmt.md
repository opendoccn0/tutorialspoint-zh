# “抢”坐标推演

* * *

即使不指定组或版本，我们也可以使用 `@Grab` 注释指定依赖项。例如，

```
@Grab('antlr')
```

现在，`Spring Boot CLI` 将下载 `2.7.7` 版本的 `antlr`，因为它存在于 `Spring Boot 2.6.3` 版本的默认依赖项元数据中。`Spring Boot` 默认维护其 `CLI`、`Maven` 依赖管理和 `Gradle` 插件中提供的所有依赖版本。每当我们声明默认依赖项元数据中存在的任何工件的依赖项而不声明版本时，将使用其表中列出的版本。

下表显示了 `Spring Boot CLI 2.6.3` 版本的默认元数据中包含的所有依赖项及其版本。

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
| com.fasterxml.jackson.

## Jackson模块

| 模块 | 描述 | 版本 |
| --- | --- | --- |
| `com.fasterxml.jackson.module` | `jackson-module-jakarta-xmlbind-annotations` | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson 模块 jaxb 注释 | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson模块 jsonSchema | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson 模块 kotlin | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson 模块 mrbean | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson模块无 ctor-deser | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson 模块 osgi | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson 模块参数名称 | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson 模块参数 | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson模块-scala_2.11 | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson模块-scala_2.12 | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson模块-scala_2.13 | `2.13.1` |
| `com.fasterxml.jackson.module` | Jackson模块-scala_3 | `2.13.1` |

## 其他组件

| 模块 | 描述 | 版本 |
| --- | --- | --- |
| `com.github.ben-manes.caffeine` | 咖啡因 | `2.9.3` |
| `com.github.ben-manes.caffeine` | 番石榴 | `2.9.3` |
| `com.github.ben-manes.caffeine` | 缓存 | `2.9.3` |
| `com.github.ben-manes.caffeine` | 模拟器 | `2.9.3` |
| `com.github.mxab.thymeleaf.extras` | 百里香额外数据属性 | `2.0.1` |
| `com.google.appengine` | `appengine-api-1.0-sdk` | `93.9.1` |
| `com.google.cloud` | 云扳手-r2dbc | `1.1.0` |
| `com.google.code.gson` | 格森 | `2.8.9` |
| `com.h2数据库` | 小时2 | `1.4.200` |
| `com.hazelcast` | 榛子 | `4.2.4` |
| `com.hazelcast` | `hazelcast-hibernate52` | `2.2.1` |
| `com.hazelcast` | `hazelcast-hibernate53` | `2.2.1` |
| `com.hazelcast` | 榛子泉 | `4.2.4` |
| `com.ibm.db2` | 联合委员会 | `11.5.7.0` |
| `com.jayway.jsonpath` | json 路径 | `2.6.0` |
| `com.jayway.jsonpath` | json 路径断言 | `2.6.0` |
| `com.microsoft.sqlserver` | `mssql-jdbc` | `9.4.1.jre8` |
| `com.oracle.database.ha` | 昂斯 | `21.3.0.0` |
| `com.oracle.database.ha` | 简单粉丝 | `21.3.0.0` |
| `com.oracle.database.jdbc` | `ojdbc11` | `21.3.0.0` |
| `com.oracle.database.jdbc` | `ojdbc11-生产` | `21.3.0.0` |
| `com.oracle.database.jdbc` | `ojdbc8` | `21.3.0.0` |
| `com.oracle.database.jdbc` | `ojdbc8-生产` | `21.3.0.0` |
| `com.oracle.database.jdbc` | 相对强弱指数 | `21.3.0.0` |
| `com.oracle.database.jdbc` | `UCP` | `21.3.0.0` |
| `com.oracle.database.jdbc` | `UCP11` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc11-调试` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc11-可观察性-调试` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc11_g` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc11dms_g` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc8-调试` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc8-可观察性-调试` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc8_g` | `21.3.0.0` |
| `com.oracle.database.jdbc.debug` | `ojdbc8dms_g` | `21.3.0.0` |
| `com.oracle.database.nls` | 奥莱18n | `21.3.0.0` |
| `com.oracle.database.observability` | 数据管理系统 | `21.3.0.0` |
| `com.oracle.database.observability` | `ojdbc11-可观察性` | `21.3.0.0` |
| `com.oracle.database.observability` | `ojdbc11dms` | `21.3.0.0` |
| `com.oracle.database.observability` | `ojdbc8-可观察性` | `21.3.0.0` |
| `com.oracle.database.observability` | `ojdbc8dms` | `21.3.0.0` |
| `com.oracle.database.r2dbc` | `oracle-r2dbc` | `0.1.0` |
| `com.oracle.database.security` | 甲骨文 | `21.3.0.0` |
| `com.oracle.database.security` | `osdt_证书` | `21.3.0.0` |
| `com.oracle.database.security` | `osdt_核心` | `21.3.0.0` |
| `com.oracle.database.xml` | 星数据库 | `21.3.0.0` |
| `com.oracle.database.xml` | `xmlparserv2` | `21.3.0.0` |
| `com.querydsl` | 查询DSL-apt | `5.0.0` |
| `com.querydsl` | 查询DSL代码生成器 | `5.0.0` |
| `com.querydsl` | `querydsl-codegen-utils` | `5.0.0` |
| `com.querydsl` | 查询DSL集合 | `5.0.0` |
| `com.querydsl` | 查询DSL核心 | `5.0.0` |
| `com.querydsl` | `querydsl-番石榴` | `5.0.0` |
| `com.querydsl` | `querydsl-hibernate-搜索` | `5.0.0` |
| `com.querydsl` | 查询DSL-JDO | `5.0.0` |
| `com.querydsl` | 查询dsl-jpa | `5.0.0` |
| `com.querydsl` | `querydsl-jpa-codegen` | `5.0.0` |
| `com.querydsl` | `querydsl-kotlin` | `5.0.0` |
| `com.querydsl` | `querydsl-kotlin-codegen` | `5.0.0` |
| `com.querydsl` | `querydsl-lucene3` | `5.0.0` |
| `com.querydsl` | `querydsl-lucene4` | `5.0.0` |
| `com.querydsl` | 查询DSL-lucene5 | `5.0.0` |
| `com.querydsl` | 查询 dsl mongodb | `5.0.0` |
| `com.querydsl` | 查询DSL-scala | `5.0.0` |
| `com.querydsl` | 查询DSL-空间 | `5.0.0` |
| `com.querydsl` | 查询dsl-sql | `5.0.0` |
| `com.querydsl` | `querydsl-sql-codegen` | `5.0.0` |
| `com.querydsl` | `querydsl-sql-空间` | `5.0.0` |
| `com.querydsl` | `querydsl-sql-spring` | `5.0.0` |
| `com.rabbitmq` | amqp 客户端 | `5.13.1` |
| `com.rabbitmq` | 流客户端 | `0.4.0` |
| `com.samskivert` | 胡须 | `1.15` |
| `com.sendgrid` | 发送网格java | `4.7.6` |
| `com.squareup.okhttp3` | 日志拦截器 | `3.14.9` |
| `com.squareup.okhttp3` | 模拟网络服务器 | `3.14.9` |
| `com.squareup.okhttp3` | 奥克卷曲 | `3.14.9` |
| `com.squareup.okhttp3` | 好的http | `3.14.9` |
| `com.squareup.okhttp3` | `okhttp-dnsoverhttps` | `3.14.9` |
| `com.squareup.okhttp3` | `okhttp-sse` | `3.14.9` |
| `com.squareup.okhttp3` | `okhttp-测试-支持` | `3.14.9` |
| `com.squareup.okhttp3` | `okhttp-tls` | `3.14.9` |
| `com.squareup.okhttp3` | `okhttp-url连接` | `3.14.9` |
| `com.sun.activation` | 雅加达激活 | `1.2.2` |
| `com.sun.mail` | 雅加达邮件 | `1.6.7` |
| `com.sun.xml.messaging.saaj` | 萨吉布尔 | `1.5.3` |
| `com.unboundid` | `unboundid-ldapsdk` | `4.0.14` |
| `zaxxer 网站` | 光CP | `4.0.3` |
| 公共编解码器 | 公共编解码器 | `1.15` |
| 公共池 | 公共池 | `1.6` |
| `去flapdoodle.embed` | `de.flapdoodle.embed.mongo` | `3.0.0` |
| `开发者未来` | `r2dbc-mysql` | `0.8.2.发布` |

## 度量标准

| 模块 | 描述 | 版本 |
| --- | --- | --- |
| `io.dropwizard.metrics` | 指标注释 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-咖啡因 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-咖啡因3 | `4.2.7` |
| `io.dropwizard.metrics` | 指标收集 | `4.2.7` |
| `io.dropwizard.metrics` | 指标核心 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-ehcache | `4.2.7` |
| `io.dropwizard.metrics` | 度量石墨 | `4.2.7` |
| `io.dropwizard.metrics` | 指标健康检查 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-httpasyncclient | `4.2.7` |
| `io.dropwizard.metrics` | 指标-httpclient | `4.2.7` |
| `io.dropwizard.metrics` | 指标-httpclient5 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jakarta-servlet | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jcache | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jdbi | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jdbi3 | `4.2.7` |
| `io.dropwizard.metrics` | 指标球衣2 | `4.2.7` |
| `io.dropwizard.metrics` | 指标球衣3 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jetty10 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jetty11 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jetty9 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jmx | `4.2.7` |
| `io.dropwizard.metrics` | 指标-json | `4.2.7` |
| `io.dropwizard.metrics` | 指标-jvm | `4.2.7` |
| `io.dropwizard.metrics` | 指标-log4j2 | `4.2.7` |
| `io.dropwizard.metrics` | 指标-logback | `4.2.7` |
| `io.dropwizard.metrics` | 指标 servlet | `4.2.7` |

## I/O与数据库

| 模块 | 描述 | 版本 |
| --- | --- | --- |
| `io.生菜` | 生菜芯 | `6.1.6.发布` |
| `io.千分尺` | 千分尺芯 | `1.8.2` |
| `io.千分尺` | 千分尺-球衣2 | `1.8.2` |
| `io.千分尺` | 千分尺注册-appoptics | `1.8.2` |
| `io.千分尺` | 千分尺注册表图集 | `1.8.2` |
| `io.千分尺` | 微米-注册表-azure-监视器 | `1.8.2` |
| `io.千分尺` | 微米-注册表-cloudwatch | `1.8.2` |
| `io.千分尺` | 微米-注册表-cloudwatch2 | `1.8.2` |
| `io.千分尺` | 千分尺注册表数据狗 | `1.8.2` |
| `io.千分尺` | 微米注册-dynatrace | `1.8.2` |
| `io.千分尺` | 测微计-注册-弹性 | `1.8.2` |
| `io.千分尺` | 测微计登记神经节 | `1.8.2` |
| `io.千分尺` | 千分尺记录石墨 | `1.8.2` |
| `io.千分尺` | 微米-注册-健康 | `1.8.2` |
| `io.千分尺` | 千分尺注册-humio | `1.8.2` |
| `io.千分尺` | 千分尺登记流入 | `1.8.2` |
| `io.千分尺` | 千分尺注册表-jmx | `1.8.2` |
| `io.千分尺` | 千分尺注册-kairos | `1.8.2` |
| `io.千分尺` | 千分尺注册新遗迹 | `1.8.2` |
| `io.千分尺` | `Micrometer-注册表-opentsdb` | `1.8.2` |
| `io.千分尺` | 微米-注册-普罗米修斯 | `1.8.2` |
| `io.千分尺` | 千分尺注册-signalfx | `1.8.2` |
| `io.千分尺` | 微米注册表 stackdriver | `1.8.2` |
| `io.千分尺` | 千分尺注册统计 | `1.8.2` |
| `io.千分尺` | 测微计配准波前 | `1.8.2` |
| `io.千分尺` | 千分尺测试 | `1.8.2` |
| `网络` | 网络全部 | `4.1.73.最终` |
| `网络` | 网络缓冲区 | `4.1.73.最终` |
| `网络` | `Netty编解码器` | `4.1.73.最终` |
| `网络` | `Netty 编解码器 DNS` | `4.1.73.最终` |
| `网络` | `netty 编解码器 haproxy` | `4.1.73.最终` |
| `网络` | `netty 编解码器-http` | `4.1.73.最终` |
| `网络` | `netty 编解码器-http2` | `4.1.73.最终` |
| `网络` | `Netty 编解码器 Memcache` | `4.1.73.最终` |
| `网络` | `Netty 编解码器 mqtt` | `4.1.73.最终` |
| `网络` | `Netty 编解码器 Redis` | `4.1.73.最终` |
| `网络` | `netty 编解码器-smtp` | `4.1.73.最终` |
| `网络` | `Netty 编解码器袜子` | `4.1.73.最终` |
| `网络` | `Netty 编解码器 Stomp` | `4.1.73.最终` |
| `网络` | `netty 编解码器 xml` | `4.1.73.最终` |
| `网络` | 网络通用 | `4.1.73.最终` |
| `网络` | `netty 开发工具` | `4.1.73.最终` |
| `网络` | Netty 示例 | `4.1.73.最终` |
| `网络` | `Netty 处理程序` | `4.1.73.最终` |
| `网络` | `Netty 处理程序代理` | `4.1.73.最终` |
| `网络` | `Netty 解析器` | `4.1.73.最终` |
| `网络` | `netty 解析器 dns` | `4.1.73.最终` |
| `网络` | `netty 解析器 dns 类-macos` | `4.1.73.最终` |
| `网络` | `netty 解析器 dns-native-macos` | `4.1.73.最终` |
| `网络` | 网络化 | `2.0.46.最终版` |
| `网络` | `netty-tcnative-boringssl-静态` | `2.0.46.最终版` |

| 网络 | Netty-tnative-类 | 2.0.46.最终版 |
| --- | --- | --- |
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
| org.apache.kafka | 连接JSON | 3.0.0 |
| org.apache.kafka | 连接Avro | 3.0.0 |
| org.apache.kafka | 连接转换器 | 3.0.0 |
| org.apache.kafka | 连接文件 | 3.0.0 |
| org.apache.kafka | 连接JDBC | 3.0.0 |
| org.apache.kafka | 连接监视器 | 3.0.0 |
| org.apache.kafka | 连接协议 | 3.0.0 |
| org.apache.kafka | 连接REST-代理 | 3.0.0 |
| org.apache.kafka | 连接Replicator | 3.0.0 |
| org.apache.kafka | 连接Runtime | 3.0.0 |
| org.apache.kafka | 连接基本身份验证扩展 | 3.0.0 |
| org.apache.kafka | 连接工具 | 3.0.0 |
| org.apache.kafka | 客户端 | 3.0.0 |
| org.apache.kafka | kafka-clients | 3.0.0 |
| org.apache.kafka | 流 | 3.0.0 |
| org.apache.kafka | stream-test-utils | 3.0.0 |
| org.apache.kafka | tools | 3.0.0 |
| org.apache.logging.log4j | log4j-1.2-api | 2.17.1 |
| org.apache.logging.log4j | log4j-api | 2.17.1 |
| org.apache.logging.log4j | log4j-core | 2.17.1 |
| org.apache.logging.log4j | log4j-jcl | 2.17.1 |
| org.apache.logging.log4j | log4j-jul | 2.17.1 |
| org.apache.logging.log4j | log4j-slf4j-impl | 2.17.1 |
| org.apache.logging.log4j | log4j-slf4j18-impl | 2.17.1 |
| org.apache.logging.log4j | log4j-web | 2.17.1 |
| org.apache.tomcat.embed | tomcat-embed-core | 9.0.56 |
| org.apache.tomcat.embed | tomcat-embed-el | 9.0.56 |
| org.apache.tomcat.embed | tomcat-embed-websocket | 9.0.56 |
| org.glassfish.jaxb | jaxb-runtime | 2.3.5 |
| org.glassfish.jaxb | txw2 | 2.3.5 |
| org.glassfish.jersey.containers | jersey-container-servlet | 2.35 |
| org.glassfish.jersey.containers | jersey-container-servlet-core | 2.35 |
| org.glassfish.jersey.core | jersey-client | 2.35 |
| org.glassfish.jersey.core | jersey-common | 2.35 |
| org.glassfish.jersey.core | jersey-server | 2.35 |
| org.glassfish.jersey.inject | jersey-hk2 | 2.35 |
| org.glassfish.jersey.media | jersey-media-jaxb | 2.35 |
| org.glassfish.jersey.media | jersey-media-json-jackson | 2.35 |
| org.glassfish.jersey.media | jersey-media-multipart | 2.35 |
| org.glassfish.jersey.media | jersey-media-sse | 2.35 |
| org.glassfish.jersey.providers | jersey-bean-validation | 2.35 |
| org.glassfish.jersey.providers | jersey-entity-filtering | 2.35 |
| org.glassfish.jersey.test-framework.providers | jersey-test-framework-provider-grizzly2 | 2.35 |
| org.glassfish.jersey.test-framework.providers | jersey-test-framework-provider-inmemory | 2.35 |
| org.glassfish.jersey.test-framework.providers | jersey-test-framework-provider-simple | 2.35 |
| org.glassfish.jersey.test-framework | jersey-test-framework-core | 2.35 |
| org.glassfish.web | jakarta.servlet.jsp.jstl | 2.0.0 |
| org.hamcrest | hamcrest | 2.2 |
| org.hdrhistogram | HdrHistogram | 2.1.12 |
| org.javassist | javassist | 3.28.0-GA |
| org.jetbrains | kotlin-stdlib | 1.6.10 |
| org.jetbrains | kotlin-stdlib-common | 1.6.10 |
| org.jetbrains | kotlin-stdlib-jdk7 | 1.6.10 |
| org.jetbrains | kotlin-stdlib-jdk8 | 1.6.10 |
| org.jetbrains.annotations | annotations | 13.0 |
| org.latencyutils | LatencyUtils | 2.0.3 |
| org.mockito | mockito-core | 4.3.1 |
| org.mockito | mockito-junit-jupiter | 4.3.1 |
| org.objenesis | objenesis | 3.2 |
| org.reactivestreams | reactive-streams | 1.0.3 |
| org.slf4j | jcl-over-slf4j | 1.7.36 |
| org.slf4j | jul-to-slf4j | 1.7.36 |
| org.slf4j | slf4j-api | 1.7.36 |
| org.springframework | spring-aop | 5.3.15 |
| org.springframework | spring-aspects | 5.3.15 |
| org.springframework | spring-beans | 5.3.15 |
| org.springframework | spring-context | 5.3.15 |
| org.springframework | spring-context-support | 5.3.15 |
| org.springframework | spring-core | 5.3.15 |
| org.springframework | spring-expression | 5.3.15 |
| org.springframework | spring-instrument | 5.3.15 |
| org.springframework | spring-jcl | 5.3.15 |
| org.springframework | spring-jdbc | 5.3.15 |
| org.springframework | spring-jms | 5.3.15 |
| org.springframework | spring-messaging | 5.3.15 |
| org.springframework | spring-orm | 5.3.15 |
| org.springframework | spring-oxm | 5.3.15 |
| org.springframework | spring-test | 5.3.15 |
| org.springframework | spring-tx | 5.3.15 |
| org.springframework | spring-web | 5.3.15 |
| org.springframework | spring-webflux | 5.3.15 |
| org.springframework | spring-webmvc | 5.3.15 |
| org.springframework | spring-websocket | 5.3.15 |
| org.springframework.boot | spring-boot | 2.6.3 |
| org.springframework.boot | spring-boot-actuator | 2.6.3 |
| org.springframework.boot | spring-boot-actuator-autoconfigure | 2.6.3 |
| org.springframework.boot | spring-boot-autoconfigure | 2.6.3 |
| org.springframework.boot | spring-boot-configuration-metadata | 2.6.3 |
| org.springframework.boot | spring-boot-configuration-processor | 2.6.3 |
| org.springframework.boot | spring-boot-devtools | 2.6.3 |
| org.springframework.boot | spring-boot-loader | 2.6.3 |
| org.springframework.boot | spring-boot-loader-tools | 2.6.3 |
| org.springframework.boot | spring-boot-starter | 2.6.3 |
| org.springframework.boot | spring-boot-starter-activemq | 2.6.3 |
| org.springframework.boot | spring-boot-starter-activemq-artemis | 2.6.3 |
| org.springframework.boot | spring-boot-starter-amqp | 2.6.3 |
| org.springframework.boot | spring-boot-starter-aop | 2.6.3 |
| org.springframework.boot | spring-boot-starter-artemis | 2.6.3 |
| org.springframework.boot | spring-boot-starter-cache | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-cassandra | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-cassandra-reactive | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-couchbase | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-couchbase-reactive | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-elasticsearch | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-jdbc | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-jpa | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-ldap | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-mongodb | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-mongodb-reactive | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-neo4j | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-redis | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-redis-reactive | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-rest | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-webflux | 2.6.3 |
| org.springframework.boot | spring-boot-starter-data-websockets | 2.6.3 |
| org.springframework.boot | spring-boot-starter-freemarker | 2.6.3 |
| org.springframework.boot | spring-boot-starter-groovy-templates | 2.6.3 |
| org.springframework.boot | spring-boot-starter-hateoas | 2.6.3 |
| org.springframework.boot | spring-boot-starter-integration | 2.6.3 |
| org.springframework.boot | spring-boot-starter-jdbc | 2.6.3 |
| org.springframework.boot | spring-boot-starter-jersey | 2.6.3 |
| org.springframework.boot | spring-boot-starter-jetty | 2.6.3 |
| org.springframework.boot | spring-boot-starter-jooq | 2.6.3 |
| org.springframework.boot | spring-boot-starter-jta-atomikos | 2.6.3 |
| org.springframework.boot | spring-boot-starter-jta-bitronix | 2.6.3 |
| org.springframework.boot | spring-boot-starter-mail | 2.6.3 |
| org.springframework.boot | spring-boot-starter-mustache | 2.6.3 |
| org.springframework.boot | spring-boot-starter-oauth2-client | 2.6.3 |
| org.springframework.boot | spring-boot-starter-oauth2-resource-server | 2.6.3 |
| org.springframework.boot | spring-boot-starter-quartz | 2.6.3 |
| org.springframework.boot | spring-boot-starter-rsocket | 2.6.3 |
| org.springframework.boot | spring-boot-starter-security | 2.6.3 |
| org.springframework.boot | spring-boot-starter-test | 2.6.3 |
| org.springframework.boot | spring-boot-starter-thymeleaf | 2.6.3 |
| org.springframework.boot | spring-boot-starter-tomcat | 2.6.3 |
| org.springframework.boot | spring-boot-starter-undertow | 2.6.3 |
| org.springframework.boot | spring-boot-starter-validation | 2.6.3 |
| org.springframework.boot | spring-boot-starter-web | 2.6.3 |
| org.springframework.boot | spring-boot-starter-webflux | 2.6.3 |
| org.springframework.boot | spring-boot-starter-websocket | 2.6.3 |
| org.springframework.boot | spring-boot-starter-xml | 2.6.3 |
| org.springframework.data | spring-data-cassandra | 3.3.1 |
| org.springframework.data | spring-data-commons | 2.6.1 |
| org.springframework.data | spring-data-couchbase | 4.3.1 |
| org.springframework.data | spring-data-elasticsearch | 4.3.1 |
| org.springframework.data | spring-data-envers | 2.6.1 |
| org.springframework.data | spring-data-gemfire | 2.6.1 |
| org.springframework.data | spring-data-jpa | 2.6.1 |
| org.springframework.data | spring-data-keyvalue | 2.6.1 |
| org.springframework.data | spring-data-ldap | 2.6.1 |
| org.springframework.data | spring-data-mongodb | 3.3.1 |
| org.springframework.data | spring-data-neo4j | 6.3.1 |
| org.springframework.data | spring-data-r2dbc | 1.4.1 |
| org.springframework.data | spring-data-redis | 2.6.1 |
| org.springframework.data | spring-data-relational | 2.3.1 |
| org.springframework.data | spring-data-rest-core | 3.6.1 |
| org.springframework.data | spring-data-rest-hal-explorer | 3.6.1 |
| org.springframework.data | spring-data-rest-webmvc | 3.6.1 |
| org.springframework.data | spring-data-redis | 2.6.1 |
| org.springframework.integration | spring-integration-core | 5.5.12 |
| org.springframework.integration | spring-integration-amqp | 5.5.12 |
| org.springframework.integration | spring-integration-cassandra | 5.5.12 |
| org.springframework.integration | spring-integration-core | 5.5.12 |
| org.springframework.integration | spring-integration-debezium | 5.5.12 |
| org.springframework.integration | spring-integration-file | 5.5.12 |
| org.springframework.integration | spring-integration-ftp | 5.5.12 |
| org.springframework.integration | spring-integration-gemfire | 5.5.12 |
| org.springframework.integration | spring-integration-graph | 5.5.12 |
| org.springframework.integration | spring-integration-http | 5.5.12 |
| org.springframework.integration | spring-integration-jdbc | 5.5.12 |
| org.springframework.integration | spring-integration-jms | 5.5.12 |
| org.springframework.integration | spring-integration-jpa | 5.5.12 |
| org.springframework.integration | spring-integration-kafka | 5.5.12 |
| org.springframework.integration | spring-integration-kafka | 5.5.12 |
| org.springframework.integration | spring-integration-mail | 5.5.12 |
| org.springframework.integration | spring-integration-mongodb | 5.5.12 |
| org.springframework.integration | spring-integration-mqtt | 5.5.12 |
| org.springframework.integration | spring-integration-r2dbc | 5.5.12 |
| org.springframework.integration | spring-integration-redis | 5.5.12 |
| org.springframework.integration | spring-integration-rmi | 5.5.12 |
| org.springframework.integration | spring-integration-sftp | 5.5.12 |
| org.springframework.integration | spring-integration-stomp | 5.5.12 |
| org.springframework.integration | spring-integration-stream | 5.5.12 |
| org.springframework.integration | spring-integration-syslog | 5.5.12 |
| org.springframework.integration | spring-integration-test | 5.5.12 |
| org.springframework.integration | spring-integration-test-support | 5.5.12 |
| org.springframework.integration | spring-integration-webflux | 5.5.12 |
| org.springframework.integration | spring-integration-websocket | 5.5.12 |
| org.springframework.integration | spring-integration-ws | 5.5.12 |
| org.springframework.integration | spring-integration-xml | 5.5.12 |
| org.springframework.integration | spring-integration-xmpp | 5.5.12 |
| org.springframework.kafka | spring-kafka | 2.8.1 |
| org.springframework.kafka | spring-kafka-test | 2.8.1 |
| org.springframework.restdocs | spring-restdocs-core | 2.0.6.RELEASE |
| org.springframework.restdocs | spring-restdocs-mockmvc | 2.0.6.RELEASE |
| org.springframework.restdocs | spring-restdocs-restassured | 2.0.6.RELEASE |
| org.springframework.restdocs | spring-restdocs-webtestclient | 2.0.6.RELEASE |
| org.springframework.security | spring-security-cas | 5.6.1 |
| org.springframework.security | spring-security-config | 5.6.1 |
| org.springframework.security | spring-security-core | 5.6.1 |
| org.springframework.security | spring-security-crypto | 5.6.1 |
| org.springframework.security | spring-security-data | 5.6.1 |
| org.springframework.security | spring-security-jwt | 1.1.1.RELEASE |
| org.springframework.security | spring-security-ldap | 5.6.1 |
| org.springframework.security | spring-security-messaging | 5.6.1 |
| org.springframework.security | spring-security-oauth2-client | 5.6.1 |
| org.springframework.security | spring-security-oauth2-core | 5.6.1 |
| org.springframework.security | spring-security-oauth2-jose | 5.6.1 |
| org.springframework.security | spring-security-oauth2-resource-server | 5.6.1 |
| org.springframework.security | spring-security-openid | 5.6.1 |
| org.springframework.security | spring-security-rsa | 1.0.10.RELEASE |
| org.springframework.security | spring-security-saml2-service-provider | 5.6.1 |
| org.springframework.security | spring-security-taglibs | 5.6.1 |
| org.springframework.security | spring-security-test | 5.6.1 |
| org.springframework.security | spring-security-web | 5.6.1 |
| org.thymeleaf | thymeleaf | 3.0.14.RELEASE |
| org.thymeleaf | thymeleaf-extras-data-attribute | 3.0.0.RELEASE |
| org.thymeleaf | thymeleaf-extras-java8time | 3.0.4.RELEASE |
| org.thymeleaf | thymeleaf-extras-springsecurity5 | 3.0.4.RELEASE |
| org.thymeleaf.extras | thymeleaf-extras-springsecurity5 | 3.0.4.RELEASE |
| org.thymeleaf.extras | thymeleaf-extras-springsecurity5 | 3.0.4.RELEASE |
| org.thymeleaf.extras | thymeleaf-extras-java8time | 3.0.4.RELEASE |
| org.thymeleaf.extras | thymeleaf-extras-java8time | 3.0.4.RELEASE |
| org.thymeleaf.extras.conditionalcomments | thymeleaf-extras-conditionalcomments | 3.0.0.RELEASE |
| org.thymeleaf.extras.java8time | thymeleaf-extras-java8time | 3.0.4.RELEASE |
| org.thymeleaf.extras.springsecurity | thymeleaf-extras-springsecurity5 | 3.0.4.RELEASE |
| org.thymeleaf.extras.ognl | thymeleaf-extras-ognl | 3.0.3.RELEASE |
| org.thymeleaf.extras.tiles3 | thymeleaf-extras-tiles3 | 3.0.2.RELEASE |
| org.thymeleaf.spring5 | thymeleaf-spring5 | 3.0.14.RELEASE |
| org.thymeleaf.spring5 | thymeleaf-spring5-dialect | 3.0.14.RELEASE |
| org.thymeleaf.springsecurity5 | thymeleaf-springsecurity5 | 3.0.4.RELEASE |
| org.thymeleaf.springsecurity5 | thymeleaf-springsecurity5-dialect | 3.0.4.RELEASE |
| org.webjars | bootstrap | 5.1.3 |
| org.webjars | d3js | 7.3.0 |
| org.webjars | datatables | 1.11.4 |
| org.webjars | font-awesome | 4.7.0 |
| org.webjars | htmx | 1.6.1 |
| org.webjars | htmx-ext-response-targets | 1.7.0 |
| org.webjars | htmx.org | 1.6.1 |
| org.webjars | htmx.org-ext-response-targets | 1.7.0 |
| org.webjars | htmx.org-ext-sse | 1.2.1 |
| org.webjars | htmx.org-ext-swap-oob | 1.1.0 |
| org.webjars | htmx.org-ext-target-error | 1.0.0 |
| org.webjars | htmx.org-ext-trigger | 1.1.0 |
| org.webjars | htmx.org-ext-value-polyfills | 1.0.3 |
| org.webjars | htmx.org-ext-validation | 1.1.1 |
| org.webjars | htmx.org-ext-variable-template | 1.1.0 |
| org.webjars | htmx.org-ext-view-transitions | 1.0.0 |
| org.webjars | htmx.org-polyfill | 0.4.0 |
| org.webjars | htmx.org-polyfill-evtlibs | 0.1.1 |
| org.webjars | htmx.org-polyfill-respec-trigtypes | 0.1.2 |
| org.webjars | htmx.org-polyfill-respec-types | 0.1.1 |
| org.webjars | htmx.org-test-ext-validation | 1.1.1 |
| org.webjars | htmx.org-test-ext-variable-template | 1.1.0 |
| org.webjars | htmx.org-test-ext-view-transitions | 1.0.0 |
| org.webjars | htmx.org-test-polyfill | 0.4.0 |
| org.webjars | htmx.org-test-polyfill-evtlibs | 0.1.1 |
| org.webjars | htmx.org-test-polyfill-respec-trigtypes | 0.1.2 |
| org.webjars | htmx.org-test-polyfill-respec-types | 0.1.1 |
| org.webjars | htmx.org-test-swagger-ui | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-api-explorer | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-data-methods-in | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-data-attributes-in | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-data-methods-out | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-data-attributes-out | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-data-methods-both | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-data-attributes-both | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-response-content-type | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-form | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-form-body | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-form-headers | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-form-path | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-form-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-in | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-out | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-out | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-out-in | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-path | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-path | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers-path | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-path-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers-path | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-path-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers-path-query | 3.49.1 |
| org.webjars | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers-path-query | 3.49.1 |
| org.webjars | jquery | 3.6.0 |
| org.webjars.npm | htmx.org | 1.6.1 |
| org.webjars.npm | htmx.org-ext-response-targets | 1.7.0 |
| org.webjars.npm | htmx.org-ext-sse | 1.2.1 |
| org.webjars.npm | htmx.org-ext-swap-oob | 1.1.0 |
| org.webjars.npm | htmx.org-ext-trigger | 1.1.0 |
| org.webjars.npm | htmx.org-ext-validation | 1.1.1 |
| org.webjars.npm | htmx.org-ext-variable-template | 1.1.0 |
| org.webjars.npm | htmx.org-ext-view-transitions | 1.0.0 |
| org.webjars.npm | htmx.org-polyfill | 0.4.0 |
| org.webjars.npm | htmx.org-polyfill-evtlibs | 0.1.1 |
| org.webjars.npm | htmx.org-polyfill-respec-trigtypes | 0.1.2 |
| org.webjars.npm | htmx.org-polyfill-respec-types | 0.1.1 |
| org.webjars.npm | htmx.org-test-ext-validation | 1.1.1 |
| org.webjars.npm | htmx.org-test-ext-variable-template | 1.1.0 |
| org.webjars.npm | htmx.org-test-ext-view-transitions | 1.0.0 |
| org.webjars.npm | htmx.org-test-polyfill | 0.4.0 |
| org.webjars.npm | htmx.org-test-polyfill-evtlibs | 0.1.1 |
| org.webjars.npm | htmx.org-test-polyfill-respec-trigtypes | 0.1.2 |
| org.webjars.npm | htmx.org-test-polyfill-respec-types | 0.1.1 |
| org.webjars.npm | htmx.org-test-swagger-ui | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-api-explorer | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-data-methods-in | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-data-attributes-in | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-data-methods-out | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-data-attributes-out | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-data-methods-both | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-data-attributes-both | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-response-content-type | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-form | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-form-body | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-form-headers | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-form-path | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-form-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-in | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-out | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-out | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-out-in | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-path | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-path | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers-path | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-path-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers-path | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-path-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-headers-path-query | 3.49.1 |
| org.webjars.npm | htmx.org-test-swagger-ui-ext-schema-both-in-out-body-headers-path-query | 3.49.1 |
| org.webjars.npm | jquery | 3.6.0 |
| org.webjars.webjars-locator | webjars-locator-core | 0.46 |

# 依赖组件列表

## org.apache.kafka

| 组件名 | 版本 |
| :--- | :--- |
| `kafka` \| 连接文件 | 3.0.0 |
| `org.apache.kafka` \| 连接 json | 3.0.0 |
| `org.apache.kafka` \| 连接运行时 | 3.0.0 |
| `org.apache.kafka` \| 连接变换 | 3.0.0 |
| `org.apache.kafka` \| 卡夫卡客户端 | 3.0.0 |
| `kafka-log4j-appender` | 3.0.0 |
| `Kafka` 元数据 | 3.0.0 |
| 卡夫卡流 | 3.0.0 |
| 卡夫卡流-scala_2.12 | 3.0.0 |
| 卡夫卡流-scala_2.13 | 3.0.0 |
| `kafka-streams-test-utils` | 3.0.0 |
| 卡夫卡工具 | 3.0.0 |
| 卡夫卡_2.12 | 3.0.0 |
| 卡夫卡_2.13 | 3.0.0 |

## org.apache.logging.log4j

| 组件名 | 版本 |
| :--- | :--- |
| `log4j-1.2-api` | 2.17.1 |
| `log4j-api` | 2.17.1 |
| log4j-应用程序服务器 | 2.17.1 |
| `log4j-cassandra` | 2.17.1 |
| log4j-核心 | 2.17.1 |
| `log4j-couchdb` | 2.17.1 |
| `log4j-docker` | 2.17.1 |
| `log4j-flume-ng` | 2.17.1 |
| `log4j-iostreams` | 2.17.1 |
| `log4j-jcl` | 2.17.1 |
| `log4j-jmx-gui` | 2.17.1 |
| `log4j-jpa` | 2.17.1 |
| `log4j-jpl` | 2.17.1 |
| log4j-7 月 | 2.17.1 |
| `log4j-kubernetes` | 2.17.1 |
| log4j-布局模板-json | 2.17.1 |
| `log4j-liquibase` | 2.17.1 |
| `log4j-mongodb3` | 2.17.1 |
| `log4j-mongodb4` | 2.17.1 |
| `log4j-slf4j-impl` | 2.17.1 |
| `log4j-slf4j18-impl` | 2.17.1 |
| log4j-spring-启动 | 2.17.1 |
| `log4j-spring-cloud-config-client` | 2.17.1 |
| log4j-标签库 | 2.17.1 |
| log4j 到 slf4j | 2.17.1 |
| `log4j-web` | 2.17.1 |

## org.apache.solr

| 组件名 | 版本 |
| :--- | :--- |
| `solr-analysis-extras` | 8.8.2 |
| `solr-analysis` | 8.8.2 |
| 太阳能电池 | 8.8.2 |
| `solr-core` | 8.8.2 |
| `solr-dataimporthandler` | 8.8.2 |
| `solr-dataimporthandler-extras` | 8.8.2 |
| `solr-langid` | 8.8.2 |
| `solr-ltr` | 8.8.2 |
| `solr-solrj` | 8.8.2 |
| `solr-test-framework` | 8.8.2 |
| 求解速度 | 8.8.2 |

## org.apache.tomcat

| 组件名 | 版本 |
| :--- | :--- |
| `tomcat-annotations-api` | 9.0.56 |
| `Tomcat-jdbc` | 9.0.56 |
| `tomcat-jsp-api` | 9.0.56 |

## org.apache.tomcat.embed

| 组件名 | 版本 |
| :--- | :--- |
| tomcat 嵌入核心 | 9.0.56 |
| `tomcat-embed-el` | 9.0.56 |
| `tomcat-embed-jasper` | 9.0.56 |
| `tomcat-embed-websocket` | 9.0.56 |

## org.aspectj

| 组件名 | 版本 |
| :--- | :--- |
| 方面 | 1.9.7 |
| 方面工具 | 1.9.7 |
| 方面编织者 | 1.9.7 |

## org.assertj

| 组件名 | 版本 |
| :--- | :--- |
| 断言核心 | 3.21.0 |

## org.awaitility

| 组件名 | 版本 |
| :--- | :--- |
| 等待性 | 4.1.1 |
| 等待-groovy | 4.1.1 |
| 等待性-kotlin | 4.1.1 |
| 等待性-scala | 4.1.1 |

## org.codehaus.groovy

| 组件名 | 版本 |
| :--- | :--- |
| 时髦的 | 3.0.9 |
| 常规蚂蚁 | 3.0.9 |
| `groovy-astbuilder` | 3.0.9 |
| `groovy-bsf` | 3.0.9 |
| groovy cli 公共资源 | 3.0.9 |
| `groovy-cli-picocli` | 3.0.9 |
| groovy 控制台 | 3.0.9 |
| groovy 日期时间 | 3.0.9 |
| `groovy-dateutil` | 3.0.9 |
| groovy 文档生成器 | 3.0.9 |
| `groovy-groovydoc` | 3.0.9 |
| `groovy-groovysh` | 3.0.9 |
| `groovy-jaxb` | 3.0.9 |
| `groovy-jmx` | 3.0.9 |
| `groovy-json` | 3.0.9 |
| `groovy-jsr223` | 3.0.9 |
| groovy 宏 | 3.0.9 |
| `groovy-nio` | 3.0.9 |
| `groovy-servlet` | 3.0.9 |
| groovy sql | 3.0.9 |
| 绝妙的摇摆 | 3.0.9 |
| groovy 模板 | 3.0.9 |
| 常规测试 | 3.0.9 |
| `groovy-test-junit5` | 3.0.9 |
| `groovy-testng` | 3.0.9 |
| `groovy-xml` | 3.0.9 |
| `groovy-yaml` | 3.0.9 |

## org.codehaus.janino

| 组件名 | 版本 |
| :--- | :--- |
| 公共编译器 | 3.1.6 |
| 公共编译器jdk | 3.1.6 |
| 贾尼诺 | 3.1.6 |

## org.eclipse.jetty

| 组件名 | 版本 |
| :--- | :--- |
| `apache-jsp` | 9.4.44.v20210927 |
| `apache-jstl` | 9.4.44.v20210927 |
| Infinispan-常见 | 9.4.44.v20210927 |
| infinispan 嵌入式查询 | 9.4.44.v20210927 |
| infinispan 远程查询 | 9.4.44.v20210927 |
| `jetty-alpn-client` | 9.4.44.v20210927 |
| `jetty-alpn-conscrypt-client` | 9.4.44.v20210927 |
| `jetty-alpn-conscrypt-server` | 9.4.44.v20210927 |
| `jetty-alpn-java-client` | 9.4.44.v20210927 |
| `jetty-alpn-java-server` | 9.4.44.v20210927 |
| `jetty-alpn-openjdk8-client` | 9.4.44.v20210927 |
| `jetty-alpn-openjdk8-server` | 9.4.44.v20210927 |
| `jetty-alpn-server` | 9.4.44.v20210927 |
| 码头注释 | 9.4.44.v20210927 |
| 码头蚂蚁 | 9.4.44.v20210927 |
| 码头客户端 | 9.4.44.v20210927 |
| 码头延续 | 9.4.44.v20210927 |
| 码头部署 | 9.4.44.v20210927 |
| 码头分布 | 9.4.44.v20210927 |
| 杰蒂·哈泽尔卡斯特 | 9.4.44.v20210927 |
| 码头之家 | 9.4.44.v20210927 |
| `jetty-http` | 9.4.44.v20210927 |
| `jetty-http-spi` | 9.4.44.v20210927 |
| 码头io | 9.4.44.v20210927 |
| 杰蒂贾斯 | 9.4.44.v20210927 |
| 贾斯皮码头 | 9.4.44.v20210927 |
| 码头 `jmx` | 9.4.44.v20210927 |
| `jetty-jndi` | 9.4.44.v20210927 |
| `jetty-nosql` | 9.4.44.v20210927 |
| 码头-openid | 9.4.44.v20210927 |
| 码头+ | 9.4.44.v20210927 |
| 码头代理 | 9.4.44.v20210927 |
| 码头快速入门 | 9.4.44.v20210927 |
| `jetty-reactive-httpclient` | 1.1.10 |
| 码头重写 | 9.4.44.v20210927 |
| 码头安全 | 9.4.44.v20210927 |
| 码头服务器 | 9.4.44.v20210927 |
| `jetty-servlet` | 9.4.44.v20210927 |
| `jetty-servlets` | 9.4.44.v20210927 |
| 码头泉 | 9.4.44.v20210927 |
| `jetty-unixsocket` | 9.4.44.v20210927 |
| 码头工具 | 9.4.44.v20210927 |
| `jetty-util-ajax` | 9.4.44.v20210927 |
| 码头网络应用程序 | 9.4.44.v20210927 |
| `jetty-xml` | 9.4.44.v20210927 |

## org.eclipse.jetty.fcgi

| 组件名 | 版本 |
| :--- | :--- |
| `fcgi-client` | 9.4.44.v20210927 |
| `fcgi-server` | 9.4.44.v20210927 |

## org.eclipse.jetty.gcloud

| 组件名 | 版本 |
| :--- | :--- |
| `jetty-gcloud-session-manager` | 9.4.44.v20210927 |

## org.eclipse.jetty.http2

| 组件名 | 版本 |
| :--- | :--- |
| `http2-client` | 9.4.44.v20210927 |
| `http2-common` | 9.4.44.v20210927 |
| `http2-hpack` | 9.4.44.v20210927 |
| `http2-http-client-transport` | 9.4.44.v20210927 |
| `http2-server` | 9.4.44.v20210927 |

## org.eclipse.jetty.memcached

| 组件名 | 版本 |
| :--- | :--- |
| `jetty-memcached-session` | 9.4.44.v20210927 |

## org.eclipse.jetty.orbit

| 组件名 | 版本 |
| :--- | :--- |
| `javax.servlet.jsp` | 2.2.0.v201112011158 |

## org.eclipse.jetty.osgi

| 组件名 | 版本 |
| :--- | :--- |
| `jetty-http-service` | 9.4.44.v20210927 |
| 码头 osgi 启动 | 9.4.44.v20210927 |
| `jetty-osgi-boot-jsp` | 9.4.44.v20210927 |
| `jetty-osgi-boot-warurl` | 9.4.44.v20210927 |

## org.eclipse.jetty.websocket

| 组件名 | 版本 |
| :--- | :--- |
| `javax-websocket-client-impl` | 9.4.44.v20210927 |
| `javax-websocket-server-impl` | 9.4.44.v20210927 |
| `websocket-api` | 9.4.44.v20210927 |

# 依赖列表

以下是项目中使用的第三方库及其版本信息。

## websocket
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.eclipse.jetty.websocket` | websocket 客户端 | 9.4.44.v20210927 |
| `org.eclipse.jetty.websocket` | websocket-通用 | 9.4.44.v20210927 |
| `org.eclipse.jetty.websocket` | websocket 服务器 | 9.4.44.v20210927 |
| `org.eclipse.jetty.websocket` | websocket-servlet | 9.4.44.v20210927 |

## org.ehcache
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.ehcache` | 高速缓存 | 3.9.9 |
| `org.ehcache` | ehcache集群 | 3.9.9 |
| `org.ehcache` | ehcache-事务 | 3.9.9 |

## org.elasticsearch
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.elasticsearch` | 弹性搜索 | 7.15.2 |
| `org.elasticsearch.client` | 弹性搜索休息客户端 | 7.15.2 |
| `org.elasticsearch.client` | 弹性搜索休息客户端嗅探器 | 7.15.2 |
| `org.elasticsearch.client` | 弹性搜索休息高级客户端 | 7.15.2 |
| `org.elasticsearch.client` | 运输 | 7.15.2 |
| `org.elasticsearch.distribution.integ-test-zip` | 弹性搜索 | 7.15.2 |
| `org.elasticsearch.plugin` | 传输 netty4 客户端 | 7.15.2 |

## org.firebirdsql.jdbc
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.firebirdsql.jdbc` | 松鸦鸟 | 4.0.5.java8 |
| `org.firebirdsql.jdbc` | jaybird-jdk18 | 4.0.5.java8 |

## org.flywaydb
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.flywaydb` | 飞路核心 | 8.0.5 |

## org.freemarker
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.freemarker` | 自由标记 | 2.3.31 |

## org.glassfish
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish` | 雅加达网 | 3.0.4 |

## org.glassfish.jaxb
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jaxb` | 代码模型 | 2.3.5 |
| `org.glassfish.jaxb` | 代码模型注释编译器 | 2.3.5 |
| `org.glassfish.jaxb` | jaxb-jxc | 2.3.5 |
| `org.glassfish.jaxb` | jaxb 运行时 | 2.3.5 |
| `org.glassfish.jaxb` | jaxb-xjc | 2.3.5 |
| `org.glassfish.jaxb` | TXW2 | 2.3.5 |
| `org.glassfish.jaxb` | txwc2 | 2.3.5 |
| `org.glassfish.jaxb` | xsom | 2.3.5 |

## org.glassfish.jersey.bundles
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.bundles` | 贾克斯里 | 2.35 |

## org.glassfish.jersey.connectors
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.connectors` | 泽西岛 apache 连接器 | 2.35 |
| `org.glassfish.jersey.connectors` | 泽西灰熊连接器 | 2.35 |
| `org.glassfish.jersey.connectors` | 泽西岛 Helidon 连接器 | 2.35 |
| `org.glassfish.jersey.connectors` | 泽西 jdk 连接器 | 2.35 |
| `org.glassfish.jersey.connectors` | 泽西岛码头连接器 | 2.35 |
| `org.glassfish.jersey.connectors` | 泽西网络连接器 | 2.35 |

## org.glassfish.jersey.containers
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.containers` | 球衣容器-grizzly2-http | 2.35 |
| `org.glassfish.jersey.containers` | 球衣容器-grizzly2-servlet | 2.35 |
| `org.glassfish.jersey.containers` | 球衣容器-jdk-http | 2.35 |
| `org.glassfish.jersey.containers` | 球衣容器-jetty-http | 2.35 |
| `org.glassfish.jersey.containers` | 泽西容器码头 servlet | 2.35 |
| `org.glassfish.jersey.containers` | 球衣容器-netty-http | 2.35 |
| `org.glassfish.jersey.containers` | 球衣容器 servlet | 2.35 |
| `org.glassfish.jersey.containers` | 球衣容器 servlet 核心 | 2.35 |
| `org.glassfish.jersey.containers` | 球衣容器简单-http | 2.35 |
| `org.glassfish.jersey.containers.glassfish` | 泽西岛-GF-EJB | 2.35 |

## org.glassfish.jersey.core
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.core` | 泽西岛客户 | 2.35 |
| `org.glassfish.jersey.core` | 泽西岛通用 | 2.35 |
| `org.glassfish.jersey.core` | 球衣服务器 | 2.35 |

## org.glassfish.jersey.ext
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.ext` | 泽西岛 bean 验证 | 2.35 |
| `org.glassfish.jersey.ext` | 球衣声明性链接 | 2.35 |
| `org.glassfish.jersey.ext` | 球衣实体过滤 | 2.35 |
| `org.glassfish.jersey.ext` | 泽西岛元服务 | 2.35 |
| `org.glassfish.jersey.ext` | 泽西岛MVC | 2.35 |
| `org.glassfish.jersey.ext` | jersey-mvc-bean 验证 | 2.35 |
| `org.glassfish.jersey.ext` | 球衣-MVC-freemarker | 2.35 |
| `org.glassfish.jersey.ext` | 球衣-MVC-jsp | 2.35 |
| `org.glassfish.jersey.ext` | 泽西岛 MVC 胡子 | 2.35 |
| `org.glassfish.jersey.ext` | 泽西岛代理客户端 | 2.35 |
| `org.glassfish.jersey.ext` | 泽西岛 servlet 可移植性 | 2.35 |
| `org.glassfish.jersey.ext` | 泽西春季4 | 2.35 |
| `org.glassfish.jersey.ext` | 泽西春季5 | 2.35 |
| `org.glassfish.jersey.ext` | 泽西-瓦德尔-多克莱特 | 2.35 |

## org.glassfish.jersey.ext.cdi
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.ext.cdi` | 泽西岛-CDI-RS-注入 | 2.35 |
| `org.glassfish.jersey.ext.cdi` | 泽西岛-CDI1x | 2.35 |
| `org.glassfish.jersey.ext.cdi` | 球衣-CDI1X-禁令-自定义-HK2-绑定 | 2.35 |
| `org.glassfish.jersey.ext.cdi` | 泽西岛-cdi1x-servlet | 2.35 |
| `org.glassfish.jersey.ext.cdi` | 泽西岛-CDI1x-交易 | 2.35 |
| `org.glassfish.jersey.ext.cdi` | 球衣-CDI1x-验证 | 2.35 |
| `org.glassfish.jersey.ext.cdi` | 泽西焊缝2-SE | 2.35 |

## org.glassfish.jersey.ext.microprofile
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.ext.microprofile` | 球衣MP配置 | 2.35 |
| `org.glassfish.jersey.ext.microprofile` | 泽西岛 MP 休息客户端 | 2.35 |

## org.glassfish.jersey.ext.rx
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.ext.rx` | 泽西-RX-客户端-番石榴 | 2.35 |
| `org.glassfish.jersey.ext.rx` | 泽西-rx-客户端-rxjava | 2.35 |
| `org.glassfish.jersey.ext.rx` | 泽西-rx-客户端-rxjava2 | 2.35 |

## org.glassfish.jersey.inject
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.inject` | 泽西岛-CDI2-SE | 2.35 |
| `org.glassfish.jersey.inject` | 球衣-hk2 | 2.35 |

## org.glassfish.jersey.media
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.media` | 泽西媒体-jaxb | 2.35 |
| `org.glassfish.jersey.media` | 球衣媒体 json 绑定 | 2.35 |
| `org.glassfish.jersey.media` | 球衣媒体 json-Jackson | 2.35 |
| `org.glassfish.jersey.media` | 球衣媒体 json-jettison | 2.35 |
| `org.glassfish.jersey.media` | 球衣媒体 json 处理 | 2.35 |
| `org.glassfish.jersey.media` | 泽西媒体报道 | 2.35 |
| `org.glassfish.jersey.media` | 泽西媒体-Moxy | 2.35 |
| `org.glassfish.jersey.media` | 泽西媒体多部分 | 2.35 |
| `org.glassfish.jersey.media` | 泽西媒体-SS | 2.35 |

## org.glassfish.jersey.security
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.security` | oauth1-客户端 | 2.35 |
| `org.glassfish.jersey.security` | oauth1 服务器 | 2.35 |
| `org.glassfish.jersey.security` | oauth1-签名 | 2.35 |
| `org.glassfish.jersey.security` | oauth2-客户端 | 2.35 |

## org.glassfish.jersey.test-framework
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.test-framework` | 球衣测试框架核心 | 2.35 |
| `org.glassfish.jersey.test-framework` | 球衣测试框架 util | 2.35 |

## org.glassfish.jersey.test-framework.providers
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.jersey.test-framework.providers` | 球衣测试框架提供商捆绑包 | 2.35 |
| `org.glassfish.jersey.test-framework.providers` | 泽西测试框架提供商外部 | 2.35 |
| `org.glassfish.jersey.test-framework.providers` | 球衣测试框架提供商-grizzly2 | 2.35 |
| `org.glassfish.jersey.test-framework.providers` | 内存中的球衣测试框架提供者 | 2.35 |
| `org.glassfish.jersey.test-framework.providers` | 球衣测试框架-provider-jdk-http | 2.35 |
| `org.glassfish.jersey.test-framework.providers` | 泽西测试框架提供商码头 | 2.35 |
| `org.glassfish.jersey.test-framework.providers` | 泽西测试框架提供商简单 | 2.35 |

## org.glassfish.web
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.glassfish.web` | 雅加达.servlet.jsp.jstl | 1.2.6 |

## org.hamcrest
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.hamcrest` | 汉克雷斯特 | 2.2 |
| `org.hamcrest` | 汉克雷斯特核心 | 2.2 |
| `org.hamcrest` | 汉克雷斯特图书馆 | 2.2 |

## org.hibernate
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.hibernate` | hibernate-c3p0 | 5.6.4.最终 |
| `org.hibernate` | Hibernate核心 | 5.6.4.最终 |
| `org.hibernate` | hibernate ehcache | 5.6.4.最终 |
| `org.hibernate` | Hibernate实体管理器 | 5.6.4.最终 |
| `org.hibernate` | 冬眠恩弗斯 | 5.6.4.最终 |
| `org.hibernate` | hibernate-hikaricp | 5.6.4.最终 |
| `org.hibernate` | Hibernatejava8 | 5.6.4.最终 |
| `org.hibernate` | hibernate jcache | 5.6.4.最终 |
| `org.hibernate` | hibernate-jpamodelgen | 5.6.4.最终 |
| `org.hibernate` | hibernate测微计 | 5.6.4.最终 |
| `org.hibernate` | hibernate-proxool | 5.6.4.最终 |
| `org.hibernate` | Hibernate空间 | 5.6.4.最终 |
| `org.hibernate` | Hibernate测试 | 5.6.4.最终 |
| `org.hibernate` | 冬眠病毒 | 5.6.4.最终 |

## org.hibernate.validator
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.hibernate.validator` | Hibernate验证器 | 6.2.0.最终版 |
| `org.hibernate.validator` | Hibernate验证器注释处理器 | 6.2.0.最终版 |

## org.hsqldb
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.hsqldb` | 数据库 | 2.5.2 |

## org.infinispan
| 依赖 | 描述 | 版本 |
| :--- | :--- | :--- |
| `org.infinispan` | infinispan 锚定键 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-api | 12.1.11.决赛 |
| `org.infinispan` | infinispan-cachestore-jdbc | 12.1.11.决赛 |
| `org.infinispan` | infinispan-cachestore-jpa | 12.1.11.决赛 |
| `org.infinispan` | infinispan 缓存存储远程 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-cachestore-rocksdb | 12.1.11.决赛 |
| `org.infinispan` | Infinispan-CDI-通用 | 12.1.11.决赛 |
| `org.infinispan` | 嵌入式 infinispan-cdi | 12.1.11.决赛 |
| `org.infinispan` | infinispan-cdi-远程 | 12.1.11.决赛 |
| `org.infinispan` | Infinispan 格子风格 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-cli-客户端 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-客户端-hotrod | 12.1.11.决赛 |
| `org.infinispan` | infinispan-客户端休息 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-cloudevents-集成 | 12.1.11.决赛 |
| `org.infinispan` | infinispan 集群计数器 | 12.1.11.决赛 |
| `org.infinispan` | infinispan 簇锁 | 12.1.11.决赛 |
| `org.infinispan` | Infinispan 共享资源 | 12.1.11.决赛 |
| `org.infinispan` | Infinispan 公共测试 | 12.1.11.决赛 |
| `org.infinispan` | infinispan 组件注释 | 12.1.11.决赛 |
| `org.infinispan` | infinispan 组件处理器 | 12.1.11.决赛 |
| `org.infinispan` | Infinispan 控制台 | 0.14.3.最终版 |
| `org.infinispan` | Infinispan核心 | 12.1.11.决赛 |
| `org.infinispan` | infinispan 扩展统计 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-hibernate-cache-commons | 12.1.11.决赛 |
| `org.infinispan` | infinispan-hibernate-cache-spi | 12.1.11.决赛 |
| `org.infinispan` | infinispan-hibernate-cache-v51 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-hibernate-cache-v53 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-jboss-编组 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-jcache | 12.1.11.决赛 |
| `org.infinispan` | infinispan-jcache-commons | 12.1.11.决赛 |
| `org.infinispan` | infinispan-jcache-远程 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-键值存储-客户端 | 12.1.11.决赛 |
| `org.infinispan` | Infinispan-Marshaller-Kryo | 12.1.11.决赛 |
| `org.infinispan` | infinispan-marshaller-kryo-捆绑包 | 12.1.11.决赛 |
| `org.infinispan` | infinispan-marshaller-protostuff | 12.1.11.决赛 |

| Group ID | Artifact ID | Version |
|---|---|---|
| org.infinispan | infinispan-marshaller-protostuff-bundle | 12.1.11.决赛 |
| org.infinispan | infinispan-多重地图 | 12.1.11.决赛 |
| org.infinispan | infinispan-对象过滤器 | 12.1.11.决赛 |
| org.infinispan | infinispan-持久性-软索引 | 12.1.11.决赛 |
| org.infinispan | infinispan 查询 | 12.1.11.决赛 |
| org.infinispan | infinispan 查询核心 | 12.1.11.决赛 |
| org.infinispan | infinispan 查询 dsl | 12.1.11.决赛 |
| org.infinispan | infinispan 远程查询客户端 | 12.1.11.决赛 |
| org.infinispan | infinispan 远程查询服务器 | 12.1.11.决赛 |
| org.infinispan | Infinispan脚本 | 12.1.11.决赛 |
| org.infinispan | infinispan 服务器核心 | 12.1.11.决赛 |
| org.infinispan | infinispan-服务器-hotrod | 12.1.11.决赛 |
| org.infinispan | infinispan-服务器-memcached | 12.1.11.决赛 |
| org.infinispan | infinispan 服务器休息 | 12.1.11.决赛 |
| org.infinispan | infinispan 服务器路由器 | 12.1.11.决赛 |
| org.infinispan | infinispan 服务器运行时 | 12.1.11.决赛 |
| org.infinispan | infinispan-服务器-testdriver-核心 | 12.1.11.决赛 |
| org.infinispan | infinispan-服务器-testdriver-junit4 | 12.1.11.决赛 |
| org.infinispan | infinispan-服务器-testdriver-junit5 | 12.1.11.决赛 |
| org.infinispan | infinispan-spring-boot-starter-嵌入式 | 12.1.11.决赛 |
| org.infinispan | infinispan-spring-boot-starter-远程 | 12.1.11.决赛 |
| org.infinispan | infinispan-spring5-common | 12.1.11.决赛 |
| org.infinispan | infinispan-spring5-嵌入式 | 12.1.11.决赛 |
| org.infinispan | infinispan-spring5-远程 | 12.1.11.决赛 |
| org.infinispan | Infinispan 任务 | 12.1.11.决赛 |
| org.infinispan | infinispan-任务-api | 12.1.11.决赛 |
| org.infinispan | infinispan 工具 | 12.1.11.决赛 |
| org.infinispan.protostream | 原始流 | 4.4.1.最终 |
| org.infinispan.protostream | 普罗托斯 |  |