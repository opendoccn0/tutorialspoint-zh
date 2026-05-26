# HANA XS应用服务

---

在SAP HANA系统中，有许多工具可用于管理HANA XS Service Classic模型和Advance模型中的应用程序开发。您可以为XS服务模型提供管理和支持服务，也可以在SAP HANA系统下进行开发。

HANA XS 应用程序服务包括 SAP HANA XS Administration Cockpit 下提供的工具，或者您也可以使用 SAP HANA Studio 在 HANA XS 服务下维护应用程序开发。

以下是 SAP HANA 系统下存在的用于管理 XS 应用程序服务的各种角色。

## 角色管理

SAP HANA 系统中存在各种角色来管理 HANA XS 应用程序服务，如下面的屏幕截图所示。

![运行](img/13545d75d83a0435fc734bc40f80b936.png)

这些角色包括：

*   **HTTP目标管理员**：完全访问 HTTP 目标配置的详细信息（显示和编辑）。
*   **HTTP目标查看器**：对 HTTP 目标配置的只读访问权限，这些配置用于指定出站连接的连接详细信息。例如，使用 SAP HANA XS 附带的服务器端 JavaScript 连接 API。
*   **运行时会议管理员**：对 SAP HANA XS 应用程序安全性和相关用户身份验证提供程序的配置设置的完全访问权限。
*   **运行时会议浏览器**：对 SAP HANA XS 应用程序安全性和相关用户身份验证提供程序的配置设置的只读访问权限。例如，SAML 或 X509。

## SAP HANA Cockpit 下的 XS 服务工具

在 `SAP HANA Cockpit` 中，您可以使用各种工具来维护 HANA XS 服务。它们是基于 Web 的工具，允许您配置和维护应用程序开发过程和环境的基本管理相关元素。

![服务工具](img/c8e567fbc1cf9c1ba90e8ce0fa0731bc.png)

这些工具包括：

*   **XS 工件管理**：用于维护单个应用程序或完整应用程序层次结构的运行时配置。
*   **XS 工作仪表板**：用于监视和维护使用 XS 作业语法定义的 SAP HANA XS 作业计划。
*   **信托经理**：用于维护证书，这些证书用于在 SAP HANA XS 应用程序使用的服务器之间建立信任关系。
*   **SMTP 配置**：此磁贴用于定义可供 SAP HANA XS 服务器上运行的所有应用程序使用的 SMTP 服务器的详细信息。
*   **用户自助服务工具**：此磁贴提供了一组工具，允许用户维护自助服务请求并管理自助服务工具。

## 如何在 `HANA Studio` 中查看 SAP HANA XS引擎的配置参数？

要在 `HANA Studio` 中查看 HANA XS Engine 的配置详细信息，请在系统视图窗格中双击 HANA 系统。导航到“配置”选项卡。

![自助服务工具](img/4686f36f4c5c874a44271ef93b846a87.png)

导航到“配置”选项卡下的 `xsengine.ini` 文件并展开该文件夹。您可以查看各种配置参数，如以下屏幕截图所示。

![查看 HANA 工作室](img/80855000f1425e6d338e4e391228edaa.png)

以下是 `xsengine.ini` 配置文件中的一些重要部分：

*   **应用程序_容器**：包含 XS Engine 信任的所有应用程序的列表。
*   **沟通**：包含与应用程序相关的连接请求和配置。
*   **客户_使用情况**：定义了 HANA 应用程序服务的客户特定使用详细信息。
*   **调试器**：用于管理调试器设置。
*   **Http服务器**：提供了 SAP HANA XS Web 服务器详细信息。`xsengine.ini` 下的其他选项用于定义 SAP HANA XS 应用程序服务配置。