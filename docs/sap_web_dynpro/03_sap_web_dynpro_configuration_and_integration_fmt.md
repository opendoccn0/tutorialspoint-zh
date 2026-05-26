# 配置与集成

---

安装ABAP应用程序服务器后，有必要对其进行正确配置以进行应用程序开发。

要查找ABAP配置的详细信息，您可以转到`SAP参考IMG → SAP NetWeaver → 应用程序服务器`

![展示](img/8874e81bf3ba251d8e268f16a6a424cc.png)

如果您使用 SAP Solman，您可以通过转至 `T-Code - SOLAR_LIBRARY` 检查此配置。

要将 Web Dynpro 与 ABAP 应用程序开发结合使用，您必须对 Web Dynpro 编程进行额外配置。

## 互联网通讯经理

您需要在 ICM 服务中设置 `HTTP/HTTPS`。服务包含以下不同的组件 -

*   服务/端口
*   服务中使用的协议 `HTTP/HTTPS`
*   处理超时
*   保持存活超时
*   服务状态 - 活动/非活动

您可以选择转到 → 服务来创建、删除、激活或停用服务。要显示 ICM 服务器缓存统计信息，请选择 `Goto → 统计信息`

## 互联网通讯框架

您应该激活 Internet 通信框架 (ICF) 服务。您可以通过转到 `SPRO → SAP 参考 IMG → SAP NetWeaver → 应用程序服务器 → Internet 通信框架 → 激活 HTTP 服务` 来激活此服务

![显示框架](img/fe022550995ec4e8d9fb503e8570dfb0.png)

当您安装应用程序服务器 ABAP 时，所有 ICF 服务都处于非活动状态。您可以使用 ICF 树下的 `T 代码 - SICF` 维护 ICF 服务。

![容易接近](img/2a2bb81b5ea0d9c84b3a6cfd90464f52.png)

您可以通过以下方式激活ICF服务 -

*   使用菜单选项，`服务/主机 → 激活`
*   使用上下文菜单并选择激活服务。

![维护服务](img/28f4b508f6e63f64d852b8da160ea81d.png)

![服务主机](img/1bcfe6d789c56c50c485bafc43847d92.png)

## 视图设计器中的布局编辑器

您应该激活 `SICF for Web Dynpro ABAP` 中的所有服务才能使用视图设计器中的布局编辑器。

### 单点登录

您应该在相关主机上设置 `SSO`。

### 完全合格域名

您应该使用完全限定的域名 `FQDN`，并且应避免使用缩写形式。