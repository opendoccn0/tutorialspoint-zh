# Nagios - 端口和协议

* * *

本章介绍了 Nagios 所包含的端口和协议。

## 协议

Nagios 使用的默认协议如下所示 -

*   http(s)、端口 80 和 443 - 产品界面在 Nagios 中基于 Web。Nagios 代理可以使用 http 来移动数据。

*   snmp，端口 161 和 162 - snmp 是网络监控的重要组成部分。端口 161 用于向节点发送请求，端口 162 用于接收结果。

*   ssh，端口 22 - Nagios 专为在 CentOS 或 RHEL Linux 上本机运行而构建。管理员可以随时通过 SSH 登录 Nagios 并执行检查。

## 港口

常见 Nagios 插件使用的默认端口如下所示 -

*   Butcheck_nt (nsclient++) 12489
*   NRPE 5666
*   NSCA 5667
*   国家大剧院 5693
*   微软SQL 1433
*   MySQL 3306
*   PostgreSQL 5432
*   MongoDB 27017, 27018
*   OracleDB 1521
*   电子邮件 (SMTP) 25、465、587
*   WMI 135、445 / 1024-1034 范围内的附加动态分配端口