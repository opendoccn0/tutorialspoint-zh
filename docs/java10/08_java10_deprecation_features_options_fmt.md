# Java 10 - 已弃用的功能和选项

JDK 10 版本已弃用 Java 库中的多个 API、功能和选项。以下为相关详情。

*   `SNMP` 监控支持已弃用 - 支持 `SNMP` 监控和 `JVM` 管理支持的 `jdk.snmp` 模块现已弃用，并标记为 `forRemoval=true`。

*   `java.security` 类已弃用 - `java.security.{Certificate, Identity, IdentityScope, Signer}` 类现已弃用，并标记为 `forRemoval=true`。

*   `javax.security.auth.Policy` API `forRemoval` - 已弃用的 `javax.security.auth.Policy` 标记为 `forRemoval=true`。

*   标记为删除的 API - 以下 API 也标记为在 Java 10 版本中删除，因为独立实现很容易获得。
    *   `java.activation`
    *   `java.corba`
    *   `java.se.ee`（聚合器）
    *   `java.transaction`
    *   `java.xml.绑定`
    *   `java.xml.ws`
    *   `java.xml.ws.annotation`