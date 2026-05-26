# SAP Universe Designer - 用户界面

***

安装 BI 客户端工具时，Universe Designer 是客户端工具的一部分，可以在 SAP BusinessObjects BI Platform Client Tools → Universe Design Tool 下打开，如下图所示 -

![宇宙设计工具](img/72806303208190f9838bc0ec892ba310.png)

在上图中，您可以看到 SAP BusinessOBjects BI 平台客户端工具下提供的信息设计工具和 Universe 设计工具。在旧版本的 Business Objects 中，只有 UDT 可用于设计 Universe。在 BO4.0 或更高版本中，引入了信息设计工具来添加在多个源上创建的 Universe。

![信息设计工具](img/6e86f9c65405957204bd9836f6203aab.png)

在上图中，您可以看到 Universe 设计工具用户界面下提供的不同选项。它既有包含通常在 Web Intelligence/Dashboard 设计器工具中可见的对象和类的“Universe”窗格，也有仅在 Universe 设计器中可见的“结构窗格”。

*   宇宙窗格
*   结构面板

在“Universe”窗格中，您可以进一步展开每个类以查看其中创建的对象。这些对象根据业务需求命名，并且易于业务用户理解。

在“结构”窗格中，Universe 设计器拖动表并将它们连接起来以创建模式。此架构视图仅对 Universe 设计者可见，对业务用户不可见。

要连接到数据源，UDT 中使用连接向导，您可以在 UDT 中创建多个连接，但每个 Universe 都是使用单个连接创建的。

Universe 设计工具提供了一个图形界面，允许您选择和查看数据库中的表。数据库表在模式图中表示为表符号。您可以使用此接口来操作表、创建链接表的联接、创建别名表、上下文以及解决架构中的循环。

支持以下架构类型：

*   星型模式
*   Snowflake 架构
*   多星型模式

Universe 存储在 CMS 存储库中，用户使用 Web 浏览器连接到 Universe。当用户连接到 Universe 时，他可以访问数据库中的所有数据。