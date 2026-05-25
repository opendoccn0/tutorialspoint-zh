# MS SQL Server - 集成服务

* * *

该服务用于执行 ETL（提取、转换和加载数据）和管理操作。BIDS（2008 年 R2 之前的 Business Intelligence Studio）和 SSDT（2012 年以来的 SQL Server Data Tools）是开发包的环境。

## SSIS基本架构

解决方案（项目集合）---> 项目（包集合）---> 包（ETL 和管理操作的任务集合）

在封装下，可以使用以下组件 -

*   控制流（容器和任务）
*   数据流（源、转换、目的地）
*   事件处理程序（发送消息、电子邮件）
*   包资源管理器（包中所有内容的单一视图）
*   参数（用户交互）

以下是打开 BIDS\SSDT 的步骤。

**步骤 1** - 根据 Microsoft SQL Server 程序组中的版本打开 BIDS\SSDT。出现以下屏幕。

![整合服务](img/ea5f081e6f488e71c52d2917ee584709.png)

**步骤 2** - 上面的屏幕显示 SSDT 已打开。转到上图中左上角的文件，然后单击新建。选择项目，然后将打开以下屏幕。

![整合服务](img/65519f8c62390f21d6c3c3646c90ea04.png)

**步骤 3** - 在上述屏幕左上角的“商业智能”下选择“集成服务”以获取以下屏幕。

![整合服务](img/826711afd034562a23ab14acbea6836a.png)

**步骤 4** - 在上面的屏幕中，根据您开发\创建包的要求选择 Integration Services 项目或 Integration Services 导入项目向导。