# 配置 SAP Ariba 采购解决方案

* * *

Ariba 管理员负责为基于 Web 的集成中的所有导出任务配置 SAP PI URL。示例 URL 如下所示：

```
SoapURL = "http://<PIserver>:<port>
   <servername>:50000/XISOAPAdapter/MessageServlet?channel=:<Businessystemname>:
   <communication_channel_name>";

```

使用 Ariba Procurement 解决方案，用户可以输入有关其订购的商品的信息。为此，Ariba 系统和 SAP ERP 系统应以相同的方式接收信息。通过设置系统参数，您可以在以下系统参数中配置接收容差。可以通过向 Ariba 联系人提交请求来设置这些参数，Ariba 支持代表将与您联系 -

*   Application.Procure.OverReceivingOperator
*   Application.Procure.OverReceivingPercentage
*   申请.采购.超额接收数量
*   Application.Procure.OverReceivingValue
*   Application.Procure.UnderReceivingOperator
*   申请.采购.接收数量不足
*   应用程序.采购.UnderReceivingValue
*   申请.采购.接收百分比不足

## 默认生成ERP订单

首次创建请购单时会生成 ERP 订单。要默认生成 ERP 订单，应在服务管理器中更改默认浏览器。

现在让我们看看默认生成 ERP 订单的步骤。

使用高级用户登录服务管理器。在左侧，您有站点管理器选项 → 客户站点。

![生成 ERP](img/18d0071b9b6cc407c4088b2d7944877d.png)

以客户支持管理员身份登录，然后单击自定义管理器 → 高级选项卡，然后选择参数。您需要搜索订购方法并单击编辑选项。

将 ariba.sap.server.SAPPOERP 移至列表顶部 → 确定 → 保存。

配置 SAP Ariba Procurement Solution 时，您还可以为将发送给供应商的采购订单定义首选订购方法。以下是支持的格式 -

*   XML
*   传真
*   网址
*   打印
*   电子邮件
*   在线的

如果此字段为空，则默认采用 URL 作为订购方法。如果您希望以 CSV 文件形式下载采购订单，则必须将首选订购方式的值设置为打印。要设置您的首选订购方式，请让您的指定支持联系人记录服务请求，随后 Ariba 客户支持代表将与您联系。

![网络设置](img/b938d1f93302b004cef8024410af728e.png)

通过使用参数，您还可以启用取消订单集成。要启用此功能，参数**Application.Procure.UseCancelOrderIntegration**必须设置为**“Yes”**。您可以提交 Ariba 服务请求，随后 Ariba 支持代表将与您联系以设置此参数值。

您还可以为采购订单标识符设置唯一的编号。默认情况下，Ariba Procurement Solution 生成从 EP10 开始的订单号。要指定您的采购订单的唯一编号，您可以提交 Ariba 服务请求，随后 Ariba 支持代表将与您联系。

在 Ariba 中，您还可以创建拆分订单，其中行项目采用不同的货币。在这种情况下，应根据不同的货币类型拆分将创建的订单。SAP ERP 系统不支持具有不同货币类型的行项目的采购订单。

要拆分订单，您需要转到“高级”选项卡并在此字段中选择“拆分订单”，然后单击“确定”。要发布订单，请单击“发布”按钮。