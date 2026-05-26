# SAP HANA 管理员 - 保护 HANA 系统

有必要在 SAP HANA 环境中实施安全以保护关键信息和访问数据库系统。您应该正确管理身份验证和授权方法，并定期审查安全策略。您还应该管理用户和角色、SAP HANA 中的审核活动、HANA 数据库中的数据加密以及系统中的客户端证书。SAP HANA 系统有许多安全设置，应谨慎实施，否则任何错误配置都可能导致未经授权的访问风险。

SAP HANA Cockpit 和 HANA Studio 为您提供了不同的选项来监控关键安全设置。

## SAP HANA 提供的安全相关功能

以下是 SAP HANA 提供的安全相关功能的列表：

- 用户和角色管理
- 身份验证和单点登录
- 授权
- 网络数据通信的加密
- 持久层数据加密

多租户 HANA 数据库的附加功能包括：

- `数据库隔离`：涉及通过操作系统机制防止跨租户攻击。
- `配置更改黑名单`：涉及防止租户数据库管理员更改某些系统属性。
- `受限功能`：涉及禁用某些提供对文件系统、网络或其他资源的直接访问的数据库功能。

## 查看 SAP HANA Cockpit 中的安全设置

要查看 SAP HANA 系统中的安全设置，请打开 SAP HANA Cockpit 并导航到 SAP HANA 安全概述组。

您应该分配角色`sap.hana.security.cockpit.roles::DisplaySecurityDashboard`来查看 HANA Cockpit 中的安全设置。

您可以在 SAP HANA 安全概述下检查每个磁贴的安全状态。您可以通过单击任何图块进一步深入查看更多详细信息。

![查看安全设置](img/f1eb8c4debf6494679e48f96d1f404df.png)