# SAP Ariba - SAP ERP 运输

* * *

要将 Ariba Procurement 解决方案与 SAP ERP 系统集成，您必须将 ERP 传输下载到您的采购解决方案。导入传输时，您应该在添加到导入队列时定义目标客户端。SAP 系统中的传输管理系统由 SAP 管理员安装和配置。

“Readme.txt”文件中提到了安装传输的顺序，该文件位于您从 `connect.ariba.com` 下载的 ZIP 文件中。您还可以导入实时集成传输。但是，您需要配置 SAP ERP 系统才能在采购解决方案中使用实时系统。

要指定目标客户端，您应该使用 SAP Transport Management 系统，`T` 代码：`STMS`

![运输管理系统](img/6ae8e83e29811ed658de626bf7cc235b.png)

在客户端 `000` 中登录到要添加为系统的 SAP 系统，然后输入事务代码 `→ STMS`。如果系统未添加，`TMS` 将检查配置文件 `DOMAIN.CFG` 并提示您创建一个。单击 `→ 选择提案并保存`。系统最初将保持“等待”状态。

要完成任务→登录域控制器系统→事务 `STMS`→转到概述→系统。您现在可以看到新系统可用。转到 SAP 系统 → 批准。

![域控制器](img/c4bcbaeb09091ca405fdaf4c3020ece9.png)