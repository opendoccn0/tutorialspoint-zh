# 连接本地 NW 系统

* * *

您可以配置 HANA Cloud 连接器以连接到本地 NetWeaver Gateway 系统。安装 HANA Cloud Connector 后，导航到管理员页面并在左侧菜单中选择“云到本地”选项。

![访问控制](img/fb3404766db5e16e922691fd9f016532.png)

要添加本地网关，请单击“+”图标（如图所示），这将打开一个新窗口以提供 NetWeaver 网关系统的详细信息 → 下一步。

![系统映射](img/3b23249f0697b2b01c62e0d98bb51008.png)

在下一步中，您需要提供与本地系统通信的协议 -

![SAP协议](img/57bf30d2c6923d428c36bbb450a03fe6.png)

在下一步中，您需要提供 NetWeaver Gateway 系统详细信息和端口号 → 下一步。您必须提供虚拟服务器的主机名，但端口号保持不变。虚拟主机名可以是用于在 HCC 配置中标识系统的任何名称。

![互联网主机](img/d26bac7f07ccdf20bcb0c7e9821028ba.png)

![虚拟主机](img/a090cf9793a4379be670aa07cc2b8674.png)

提供Principal Type，如果使用HTTP通信，可以保持默认，在下一个窗口→下一步中传递描述。

![主要类型](img/2b0484a34a8188954661faa8f2cebbef.png)

![SAP描述](img/8529d27cc90efb6053a29b8e5db353f1.png)

要测试连接，请单击“检查内部主机”复选框，然后单击完成按钮以完成连接。您还可以通过单击“+”图标添加 NetWeaver Gateway 系统上的可访问资源。

![可用资源](img/06f2ea4bb03361929530ade7b1a58adf.png)

在 URL 路径选项中提供正斜杠 (/) → 选择“路径和子路径”复选框 → 保存。

![添加资源](img/91d42ce66815f391bf645a2a2e363950.png)