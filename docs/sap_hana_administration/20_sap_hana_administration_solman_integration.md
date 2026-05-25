# SAP HANA 管理员 - Solman 集成

* * *

您还可以使用 SAP Solution Manager 支持您的 SAP HANA 系统。要使两个系统相互通信，您需要将 SAP HANA 系统注册到 SAP 解决方案管理器的系统架构目录 (SLD)。该目录包含有关架构和软件组件版本的信息。SAP 系统可以配置为在 SLD 下注册。SLD 管理有关系统环境中所有可安装和已安装元素的信息。

## 重要检查

要在 SLD 下注册您的 SAP HANA 系统，您应该满足以下先决条件 -

*   您的 SAP HANA 系统应安装 SAP HANA 数据库生命周期管理器 (HDBLCM)。

*   您应该使用SID的管理员帐户登录<adm>证书。</adm>

*   SAP HANA 系统正在运行。

要在 SLD 下执行 SAP HANA 系统的集成，请打开 SAP HANA Database Lifecycle Manager GUI。您可以通过 HANA 主控室或通过 HANA Studio → Platform Lifecycle Manager 打开 SAP HANA Database Lifecycle Manager。

![注册 SAP HANA](img/b746eae8394e94fa4b7d01c4a3fff5bc.png)

导航到 SAP HANA 平台生命周期管理下的配置系统架构注册表配置。

![登记](img/a444160ac27e4f9f0122bc737edb4cf6.png)

在系统景观目录下输入以下信息 -

*   **SLD 主机名**- 安装 SLD 系统的主机的名称。

*   **SLD 端口**- 输入 SLD 的标准 HTTP 访问端口。

*   **SLD 用户名**- 输入 SLD 系统的用户。必须是运行SLD系统的主机上已经存在的用户。

*   **SLD 密码**- 输入 SLD 系统的密码。

*   **使用 HTTPS** - 在这里您可以指定是否使用 HTTPS。

单击“运行”按钮，完成“系统景观目录”下的配置。

您还可以通过执行以下命令从命令行执行上述步骤 -

```
./hdblcm --action=configure_sld 

```

使用命令行输入上述指定参数。选择**“y”**以完成 SLD 下的配置。