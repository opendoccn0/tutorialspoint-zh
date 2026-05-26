# Power BI - 管理角色

Power BI 管理角色分配给需要 BI 管理门户管理员权限的人员，而不授予 Office 365 访问权限。

要提供管理员访问权限，请导航到 Office 365 管理中心，选择用户，然后选择活动用户。

导航到“角色”选项卡并单击“编辑”选项。

![角色选项卡](img/accdda3c2365eb4889ed02faa9739804.png)

导航到自定义管理员选项卡并选择 `Power BI` 服务管理员。

![自定义管理员选项卡](img/a9fe3db3621424b9a756f8fc53ab7583.png)

## 购买

`Power BI` 是 `Microsoft` 新设计的工具，由以下组件组成：

- `Power BI` 桌面版
- `Power BI` 服务
- 连接器网关

`Power BI Desktop` 是一款免费工具，可以从 `Microsoft` 站点安装，无需任何额外费用。

[https://powerbi.microsoft.com/en-us/pricing/](https://powerbi.microsoft.com/en-us/pricing/)

![Power BI 桌面免费工具](img/f36f00595e211d19a9a17d72040f81b1.png)

这是直接下载 `Power BI` 文件的链接：

[https://www.microsoft.com/en-us/download/details.aspx?id=45331](https://www.microsoft.com/en-us/download/details.aspx?id=45331)

![下载 Power BI 文件](img/e540c7dc22a4c3288f0ac0a235ef1c06.png)

![选择下载](img/75b9f72a8f242ffa539a2124227e3cae.png)

`Power BI Pro` 有 60 天免费试用期，然后可以按 9.99 美元/用户/月的价格购买。`Power BI Premium` 根据每个节点/月的容量定价。

`Power BI` 还提供本地报表服务器，可用于发布报表，并可以稍后灵活地迁移到云环境。

[https://powerbi.microsoft.com/en-us/report-server/](https://powerbi.microsoft.com/en-us/report-server/)

![本地报表服务器](img/9b7e373ab8b9f8e9560283e25f7335ed.png)

`Power BI Pro Report Server` 也提供试用版，根据公司网站，`Power BI Report Server` 提供对数据和见解的访问，以及现代本地解决方案中 `SQL Server Reporting Services` 的企业报告功能。

它有助于直观地探索数据并快​​速发现模式，从而做出更好、更快的决策。同时，它根据业务需求生成格式精确的报告。由于 `Power BI` 报表服务器基于经过验证的企业级平台，因此您还可以自信地扩展到数千个用户。

## REST API

在 `Power BI` 中，还可以使用 `REST API` 实时推送数据。使用 `Power BI REST API`，您可以创建数据集、仪表板、添加和删除行以及获取组。

可以使用以下任何技术创建 `Power BI REST API`：

- .NET
- jQuery
- Ruby

要对 `Power BI` 进行身份验证，您需要获取 `Azure Active Directory` 令牌，这可以允许您的应用程序访问 `Power BI` 仪表板。

以下是在 `Power BI` 服务中从 `Azure AD` 获取授权代码的 `C#` 代码。

![Azure AD Power BI 服务](img/19109a1e05d4a50f04ff02917adf5805.png)

## 安全

当用户使用 `Power BI` 服务进行身份验证时，`Power BI` 中将使用 `Azure Active Directory (AAD)` 身份验证。`Power BI` 登录凭据可以是用户用于设置其 `BI` 帐户的电子邮件帐户，并且是有效的用户名。

`Power BI` 提供 `Azure` 云使用的安全级别，其中包括以下安全级别：

- 多租户环境安全
- 网络安全
- 基于 `AAD` 的安全性

对于数据存储，`Power BI` 中使用两种不同的存储库：

- `Azure Blob` 存储
- `Azure SQL` 数据库

`Azure BLOB` 存储用于存储用户上传的数据，`Azure SQL` 数据库用于存储系统数据。`Power BI` 安全主要基于 `Azure` 云中提供的数据和网络安全功能，身份验证也基于 `Azure AD`。