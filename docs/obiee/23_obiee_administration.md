# OBIEE – 管理

* * *

在 OBIEE 10g 中，大多数 OBIEE 管理任务主要通过管理工具、基于 Web 的演示服务器管理屏幕或通过编辑文件系统中的文件来执行。大约 700 个左右的配置选项分布在多个工具和配置文件中，其中一些选项（例如用户和组）嵌入到不相关的存储库（RPD）中。

在 OBIEE 11g 中，所有管理和配置任务都转移到融合中间件控制（也称为企业管理器）中。

OBIEE 10g 中存在的管理工具也存在于 11g 中，用于维护 BI 服务器使用的语义模型。它在维度处理和新数据源方面几乎没有增强。一个重大变化是围绕安全性 - 当您打开“安全管理器”对话框时 -

转至管理 → 身份 → 安全管理器 出现对话框。

![行政](img/bd1988ac9e1229a3b4040313badca9a8.png)

用户和应用程序角色现在在 WebLogic Server 管理控制台中定义。您可以使用安全管理器定义到其他 LDAP 服务器的附加链接、注册自定义身份验证器并设置过滤器等。在上面的屏幕截图中，用户列表中显示的用户是 WebLogic Server 的 JPS（Java 平台安全性）中保存的用户。 ) 服务，并且 RPD 本身不再有任何用户和组。

上面的快照中没有管理员用户。它具有标准管理员用户，您在安装 OBIEE 时将其设置为 WebLogic Server 管理员，该用户通常具有用户名 weblogic。

还有两个额外的默认用户： OracleSystemUser - 各种 OBIEE Web 服务使用此用户与 BI 服务器进行通信，BI Publisher 使用 BISystemUser 连接到 BI 服务器作为数据源。

在“应用程序角色”选项卡中，您可以看到默认应用程序角色列表 - BISystem、BIAdministrator、BIAuthor 和 BIConsumer - 它们用于授予对演示服务器功能的访问权限。

## 在 OBIEE 中创建用户

要创建新用户，请登录到 WebLogic Server 管理控制台 → 从 Fusion Middleware Control 菜单转到 Security Realms → 选择 myrealm → 选择 Users and Groups。单击“用户”选项卡，它将显示现有用户的列表。

单击新建。→ 打开新用户对话框 → 输入用户的详细信息。您还可以使用“组”选项卡为用户定义组，或将用户分配到现有组。

![在 OBIEE 中创建用户](img/c2810fc8e740245820d188688e1ee8a2.png)

## 配置和元数据文件

以下是 OBIEE 11g 中的关键文件位置 -

### RPD 目录

```
C:\Middleware\instances\instance1\bifoundation\OracleBIServerComponent\
coreapplication_obis1\repository

```

### NQS配置文件

```
C:\Middleware\instances\instance1\config\OracleBIServerComponent\coreapplication_obis1\
nqsconfig.INI

```

### NQClusterConfig.ini

```
C:\Middleware\instances\instance1\config\OracleBIApplication\coreapplication\
NQClusterConfig.INI

```

### nqquery.log

```
C:\Middleware\instances\instance1\diagnostics\logs\OracleBIServerComponent\
coreapplication_obis1\nqquery.log

```

### nqserver.log

```
C:\Middleware\instances\instance1\diagnostics\logs\OracleBIServerComponent\
coreapplication_obis1\nqserver.log

```

### nqs服务器

```
C:\Middleware\Oracle_BI1\bifoundation\server\bin\nqsserver.exe

```

### 网猫目录

```
C:\Middleware\instances\instance1\bifoundation\OracleBIPresentationServicesComponent\
coreapplication_obips1\catalog\

```

### 实例配置文件

```
C:\Middleware\instances\instance1\config\OracleBIPresentationServicesComponent\
coreapplication_obips1\instanceconfig.xml

```

### xdo配置文件

```
C:\Middleware\instances\instance1\config\OracleBIPresentationServicesComponent\
coreapplication_obips1\xdo.cfg

```

### sawlog0.log

```
C:\Middleware\instances\instance1\diagnostics\logs\OracleBIPresentationServicesComponent\
coreapplication_obips1\sawlog0.log

```

### 锯服务器程序

```
C:\Middleware\Oracle_BI1\bifoundation\web\bin\sawserver.exe

```

转到概述。您还可以通过 OPMN 停止、启动和重新启动所有系统组件，例如 BI Server、Presentation Server 等。

![配置和元数据文件](img/fdf99fa04198c1f7b9d7d442a3ef6e15.png)

您可以单击容量管理、诊断、安全或部署选项卡来执行进一步的维护。

## 容量管理

我们有以下四个选项可用于容量管理 -

*   通过 DMS 收集的指标。

*   所有单个系统组件的可用性（允许您单独停止、启动和重新启动它们）。

*   可扩展性用于结合“横向扩展”安装选项来增加集群中 BI 服务器、演示服务器、集群控制器和调度程序的数量。

*   性能选项允许您打开或关闭缓存以及修改与响应时间相关的其他参数。

![容量管理](img/7d00ccbd60dc063b748088ec10ec75c9.png)

**诊断**-**日志消息向**您显示所有服务器错误和警告的视图。**日志配置**允许您限制日志的大小以及其中包含的信息。

**安全性**- 用于启用 SSO 并选择 SSO 提供商。

**部署**-**演示**允许您设置仪表板默认值、部分标题等。**调度程序**用于设置调度程序架构的连接详细信息。**Marketing**用于配置 Siebel Marketing Content Server 连接。**邮件**选项用于设置邮件服务器以发送电子邮件警报。**存储库**用于上传新的 RPD 供 BI 服务器使用。