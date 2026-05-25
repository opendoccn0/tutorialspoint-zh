# SAP IDM - 使用 SAP BW 的身份报告

* * *

您还可以使用 SAP Business Warehouse 系统进行报告。要使用 BW 进行报告，您应该设置 SAP IDM 和 BW 之间的连接。发布您需要将身份存储数据传输到 BW。要连接 SAP BW，您可以使用 IdM Developer Studio 中提供的 SAP 包。

使用 SAP BW 进行报告时需要以下软件组件 -

*   身份中心

*   虚拟目录服务器 (VDS)

*   SAP NetWeaver BW

*   BW系统上的Web服务

要开始数据传输，您需要在身份中心创建一个作业，以触发从虚拟目录服务到 BW 系统上的持久暂存区域的 Web 服务调用。

您可以根据要传输的数据量配置多个呼叫。这既用于数据的初始加载，又用于执行后续的增量加载。

![使用 SAP BW 进行身份报告](img/7750d001f9c68ebfea535e2eed5b0d16.png)