# UDT 与 IDT 比较

Universe 设计工具和信息设计工具都是 SAP BusinessObjects 客户端工具的一部分。在旧版本的 SAP BusinessObjects BOXI R3、BOXI R2 中，UDT 是在数据库和报告工具之间创建语义层的唯一工具。

在 BO 4.0 中，首次引入了 IDT，它允许使用支持多源的 Universe 进行报告。在 IDT 之前，创建支持多源的 Universe 的唯一选项是使用链接的 Universe。链接宇宙用于共享公共组件，例如来自不同数据源的参数、类、对象或联接。从 BO 4.x 开始，IDT 和 UDT 都是 SAP BusinessObjecs 客户端工具的一部分。

![业务对象](img/937506df29fe837236a9710f2e2c7542.png)

## UDT 和 IDT 之间的主要区别

在 UDT 中，Universe 是使用文件扩展名`.unv`创建的。在 IDT 中，Universe 文件扩展名更改为`.unx`文件。在IDT中打开`.unv`文件，不能直接打开，但是可以将`.unv`文件转换为`.unx`文件，在信息设计工具中打开。您无法在 Universe Design 工具中打开 IDT `.unx`文件，也无法将其转换为`.unv`文件。

Universe 设计工具支持单一来源。IDT 支持多源，这意味着在创建 Universe 时可以从不同的数据源提取数据。

| 宇宙设计工具 (UDT) | 信息设计工具（IDT） |
| --- | --- |
| 宇宙文件扩展名 -`.unv` | 宇宙文件扩展名 -`.unx` |
| 您无法打开`.unx`文件，也无法将其转换为`.unv`以在 UDT 中打开 | 您可以通过将`.unv`文件转换为`.unx`文件扩展名来打开`.unv`文件 |
| 它是单一来源启用的 | 它启用了多源 |
| 无法直接连接 Dashboard Designer 和 Crystal Reports 最新版本 | 可直接连接 Dashboard Designer 和 Crystal Reports 最新版本 |