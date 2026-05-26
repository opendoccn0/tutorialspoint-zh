# OBIEE——架构

OBIEE 架构涉及处理最终用户请求所需的各种 BI 系统组件。

## OBIEE 系统实际上是如何运作的？

来自最终用户的初始请求被发送到演示服务器。表示服务器将此请求转换为逻辑 SQL 并将其转发到 BI 服务器组件。BI 服务器将其转换为物理 SQL 并将其发送到数据库以获得所需的结果。该结果通过相同的方式呈现给最终用户。

下图显示了详细的 OBIEE 架构 -

OBIEE 架构包含 Java 和非 Java 组件。Java 组件是 `Web Logic Server` 组件，非 Java 组件称为 `Oracle BI` 系统组件。

![奥比系统](img/eec3310c90f1946ebf48a011c1f2d6cc.png)

### 网络逻辑服务器

OBIEE 系统的这一部分包含管理服务器和受管服务器。管理服务器负责管理受管服务器的启动和停止进程。托管服务器包括 `BI Plugin`、`Security`、`Publisher`、`SOA`、`BI Office` 等。

### 节点管理器

节点管理器触发自动启动、停止、重新启动活动，并为管理和受管服务器提供流程管理活动。

### Oracle 流程管理器和通知服务器 (OPMN)

`OPMN` 用于启动和停止 BI 系统的所有组件。它由融合中间件控制器管理和控制。

### Oracle BI 系统组件

这些是 OBIEE 系统中的非 Java 组件。

### Oracle 商业智能服务器

这是 `Oracle BI` 系统的核心，负责提供数据和查询访问功能。

### BI 演示服务器

它负责将最终用户请求的数据从 BI 服务器呈现给 Web 客户端。

### 调度程序

该组件提供 BI 系统中的调度功能，并且它有自己的调度程序来调度 OBIEE 系统中的作业。

### Oracle BI Java 主机

它负责使 BI 演示服务器能够支持 `BI Scheduler`、`Publisher` 和图形的各种 Java 任务。

### BI 集群控制器

这用于负载平衡目的，以确保负载均匀分配给所有 BI 服务器进程。

```
if (condVar > someVal) {console.log("xxx")}
```