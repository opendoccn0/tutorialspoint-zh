# SAP HANA 云 - 连接器 (HCC)

* * *

要将 HANA 云平台连接到本地系统，您可以安装 HANA 云连接器并将其配置为与 HANA 云平台进行通信。访问本地 NetWeaver Gateway 并使用 IDE 开发自定义应用程序需要 HANA Cloud Connector。要将 HANA Cloud Connector 与 SAP HANA Cloud 平台结合使用，您必须拥有 HANA Cloud 帐户。

## 安装 HANA 云连接器

您可以从此链接下载 HANA Cloud 连接器 HCC v2.9 或更高版本 - [https://tools.hana.ondemand.com/](https://tools.hana.ondemand.com/#cloud)

![云连接器](img/939bb220a5d72c36ac35312ff8aa410e.png)

作为必要条件，您应该在虚拟机/本地系统上安装 JAVA JDK，或者也可以安装 SAP JDK8。默认情况下，它使用端口 8443 并继续执行安装步骤。

安装 HCC 后，您必须通过导航到系统上的 Services.msc 来启动连接器服务。

![云连接器](img/f8296dddaf42c0b163d261040d690f6a.png)

要访问 HANA Cloud Connector 管理员，请导航到此 URL - **https://localhost:8443./**

*   默认用户名 - 管理员
*   默认密码 - 管理

![连接器登录](img/e9ff4a889be09a07484478941102190c.png)

在 SAP HANA 云管理员页面上，您需要提供云平台环境的详细信息。需要以下信息 -

*   景观 - 从下拉列表中选择 hanatorial.ondemand.com
*   帐户名称 - 提供“用户 ID”，包括试用版
*   显示名称 - 与帐户名称相同
*   帐户用户 - 无需试用即可提供云“用户 ID”
*   提供HANA云平台密码完成连接
*   HTTPS 代理 - 景观需要代理详细信息才能访问互联网，请根据要求提供详细信息

![连接器管理员](img/5d001af1b7a396c9d947cd401f073994.png)