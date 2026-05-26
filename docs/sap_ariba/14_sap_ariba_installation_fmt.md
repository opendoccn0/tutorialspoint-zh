# SAP Ariba - 安装

在本章中，我们将学习如何安装 SAP Ariba。安装 SAP Ariba 时请考虑以下事项 -

*   SAP Ariba Notes 安装
*   SAP Ariba 适配器安装
*   Ariba 功能配置
*   SAP Ariba Web 服务配置
*   根据业务需求定制适配器

要安装 SAP Ariba Adapter，您需要访问`support.ariba.com`并使用您的`SID`和密码登录。

![登录](img/59dc993ecb8fdb7e5a3a902657803c0a.png)

要下载软件，您需要有`DSC`（指定支持联系人）`ID`。新用户可以在 Ariba 门户上注册。打开`https://support.ariba.com` → 新用户注册

![用户注册](img/c58137751ac81af65e385f667edcade5.png)

登录 Ariba Portal 后，搜索`Ariba Network Adapter for SAP NetWeaver`。如前所述，`Ariba Network Adapter`仅适用于`DSC`。

![网络适​​配器](img/12461db43db7ee42d5c90232acc5263c.png)

下一步是将所需的 AN 适配器文件 (`.tpz`) 导入 SAP Enterprise Service Repository。

![适配器文件](img/bd5edb5c0bd79c246d8d79c9599b3cf9.png)

您需要将所需的 Ariba Network 产品和组件定义 (`.zip`) 导入到 System Landscape 目录`SLD`中。

![网络产品](img/a694e864524b322f605be7e4399de1e6.png)

以下是可用于解决任何问题的 Ariba 故障排除代码 -

### 使用 SLG1 - 应用程序日志：显示日志事务代码

![显示日志](img/63ddc767f9a2f336afc41f56365c1231.png)

### 使用 SXI_MONITOR - 消息监视器事务代码

![消息监控事务代码](img/b4ce83ae527f7792b461a446646766e5.png)

### 使用 SBGRFCMON - bgRFC 监控事务代码

![监控交易代码](img/984907a3d01923386d24f816de11cb67.png)

应使用以下消息类型来启用集成 -

*   订单请求（出站）
*   确认请求（入站）
*   发货通知请求（入库）
*   服务条目请求（入站）
*   收据请求（出站）
*   发票详细信息请求（入站）
*   `CopyRequest.InvoiceDetailRequest`（出站）
*   状态更新请求（出站）
*   付款建议请求（出站）
*   `CopyRequest.PaymentProposalRequest`（入站）
*   付款汇款请求（汇出）
*   `PaymentRemittanceStatusUpdateRequest`（出站）