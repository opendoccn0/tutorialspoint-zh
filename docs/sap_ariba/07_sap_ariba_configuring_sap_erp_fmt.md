# SAP Ariba - 配置 SAP ERP

SAP Business Suite 可以使用`Ariba Network Integration 1.0`附带的非修改附加组件连接到`Ariba`网络。使用这些附加组件，您可以以`SAP Ariba cXML`支持的格式发送或接收消息。

通过使用`Ariba`附加组件，您可以将单个`SAP ERP`系统或多个系统与`Ariba`网络集成。可以直接执行集成，也可以使用中间件执行集成。常见的集成选项之一是使用`HANA Cloud Integration (HCI)`。通过`Ariba Network Integration 1.0`，以下商务套件可以连接到`Ariba`网络 -

* `SAP ERP`
* `SAP SRM`
* `SAP SNC`

以下是使用`Ariba Network Integration 1.0`的好处 -

* 您不需要额外的基础设施或系统即可连接`SAP Business Suite`。
* `Ariba Network Integration`最低支持`SAP ERP 6.0`。
* 通过使用`Ariba`附加组件，网络复杂性得以消除。
* 它不需要执行任何升级、更新。
* `Ariba Network`集成应部署在您想要集成的每个`ERP`系统上。

![SAP云](img/2c4f2074927ec720236ab16020c855db.png)

## 集成的产品要求

在本节中，我们将研究集成的产品要求。

### SAP ERP版本

* `SAP ERP`系统从`SAP ERP 6.0`开始。
* 支持`SAP ERP`核心功能的`Ariba`集成场景。

### Ariba 网络集成附加组件

* `Ariba Foundation`
* 从`AS ABAP 7.0000`开始的附加组件`ARBFNDI1`
* 从`AS ABAP 7.01`开始附加组件`ARBFNDI2`

### Ariba ERP

* 附加组件`ARBERPI1`基于附加组件`ARBFNDI1`

### Ariba Network（云环境中）

* `SAP NetWeaver PI`（可选）- 这是连接`SAP ERP`与`Ariba Network`的中间件。
* 从`SAP NetWeaver PI 7.1`开始。
* Java 堆栈足够，因此`SAP NetWeaver PI` - 仅支持 JAVA (`AEX`)。
* 带有`Ariba cXML`接口的`ESR`内容。
* 适用于`SAP NetWeaver`的`Ariba`网络适配器（从`Release Cloud Integration 1.0`开始） - 针对`SAP NetWeaver PI 7.1`发布，直至`SAP NetWeaver PI 7.4`的`EHP1`。

## 不同的整合方式

`Ariba Integration Toolkit`是一个基于 Java 的工具，可用于上传主数据或从`SAP ERP`系统下载交易数据。借助`Ariba Integration Toolkit`，它可以读取`CSV`文件、压缩文件并使用`HTTP`将其作为`MIME`消息发送到`Ariba`采购解决方案。可以通过以下方式进行集成 -

* 基于文件的集成
* 基于Web服务的集成
* 直接连接
* 使用中间件连接

### 基于文件的集成

您可以使用基于文件的集成将主数据和事务数据从`SAP`移动到`Ariba`系统。以`.csv`文件形式从`SAP`中提取的主数据。这些`.csv`文件使用`Ariba`工具包传输到`Ariba`系统。

下图显示了基于文件的集成和主数据导入到`Ariba`。

![客户环境](img/5a2e4cd9530f9a9181b616002275c5c7.png)

按照以下步骤使用基于文件的集成方法将事务数据从`SAP`传输到`Ariba` -

* 第一步，数据传输工具以`*.csv`文件的形式从`Ariba`采购解决方案导出数据。
* `Ariba`提供的`ABAP`程序然后读取这些`*.csv`文件并将数据传输到`SAP ERP`。
* 然后，`ABAP`程序从`SAP ERP`检索每个出口交易的状态。
* 数据传输工具读取这些`*.csv`文件并将其更新到`Ariba`中。

![基于文件的集成](img/b2153940e43a74b3529e675e1882d099.png)

### 基于Web服务的集成

这用于使用`SAP PI`执行`Ariba`与`SAP ERP`的实时集成，并且此集成选项默认可用。如果您使用任何其他中间件（例如`SOA`），则需要手动配置设置。在基于 Web 服务的集成中，基于`WSDL`生成`SOAP`消息，并使用`SAP Process Integration PI`将其分派到 Web 服务服务器。

### 使用直接连接进行集成

通过直接集成，`.csv`文件从`SAP ERP`移动到`Ariba`系统。包含主数据的`.CSV`文件以`SOAP`消息的形式发送到`Ariba`系统。`Ariba Cloud Integration 4.0`或更高版本提供主数据的直接集成选项，`6.0`或更高版本提供事务数据集成。

### 中介连接集成

中介连接集成在`Ariba Cloud Integration 5.0`或更高版本中可用，并且可用于`6.0`或更高版本的事务数据移动。中介连接集成方法可与`SAP PI`一起使用来交换文件数据或通过以`SOAP`消息的形式发送信息。

当您使用`SAP PI`进行集成时，您需要定义接收方和发送方通信通道。请注意，`SAP Ariba`为`SAP PI/PO`集成提供了`Ariba Network`适配器，被称为`SAP`业务应用程序的附加模块，允许在`Ariba Network`之间发送和接收`cXML`格式的文档。通过遵循`Ariba SN cXML`标准，还可以开发自己的网络适配器，而无需购买商业适配器。

以下屏幕截图显示了`SAP PI/PO`集成的接收方通信通道 -

![接收器通讯](img/3c38f56ed8af4d56ebf000f21e0133fb.png)

以下屏幕截图显示了`SAP PI/PO`的发送方通信通道 -

![发件人通讯](img/9b484f2f79bb595460148f6ba86e0899.png)