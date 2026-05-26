# SAP HANA 管理员 - 启动 HANA 系统

* * *

在分布式环境中，需要执行HANA系统的启动。它可能是在维护任务、备份和恢复或其他原因之后发生的。可以使用 SAP HANA cockpit Offline Administration 或使用 SAP HANA Studio 启动单个系统或多个系统。

## 使用 HANA Cockpit 启动系统

导航到 SAP HANA 数据库管理 → SAP HANA Cockpit for Offline Administration。

![导航](img/9a943c779c29daed3bca4c00e5b9ec2c.png)

单击 SAP HANA 主控室主页上的“启动”、“停止”、“重新启动”磁贴，导航至打开“系统操作”应用程序以进行离线管理。

![开放系统操作](img/9a482e9bfcdb6d32357cc181f72025f5.png)

在底部，您可以选择启动系统。当您单击“启动系统”时，数据库服务将一一启动。如果您的环境包含多租户数据库容器，它将启动所有租户数据库的服务。

当所有服务启动成功后，系统状态显示“正在运行”。

![跑步](img/5f8f9dee6480de4d605f21363db182cc.png)

```
if (condVar > someVal) {console.log("xxx")}
```