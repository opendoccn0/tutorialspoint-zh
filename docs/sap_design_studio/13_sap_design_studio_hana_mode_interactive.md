# SAP Design Studio - HANA 模式交互

* * *

SAP Design Studio 在本地启动，可以通过转到**Tools → Preferences**将设置更改为 SAP HANA 模式。

在应用设计中，需要选择SAP HANA作为设计模式，而不是本地，并且可以使用SAP HANA作为数据源来设计应用。

![设计模式](img/76e225d27a73dda052cde2330e5530d8.png)

您需要重新启动，并在启动模式下将其更改为 Design Studio。单击“确定”后，它会要求您重新启动 Design Studio。

![重新开始](img/98bc0350837fbfcf4d8c4674eea6f962.png)

您现在可以使用 SAP HANA 连接添加数据源。

## 连接到流数据源

SAP 中的流数据源允许您在 Design Studio 中创建实时数据的可视化。要连接到流数据源，您应该安装实时包和 Design Studio 1.4。

您可以从 SAP Marketplace 下载这些内容。要安装实时包，请转到**“工具”→“安装 Design Studio 扩展”**。

![安装扩展](img/ad6aff3b461a6f20c7c2a99df5480d64.png)

您可以通过转到“帮助”选项卡来检查实时功能。

![帮助选项卡](img/844ca86cfc7a3b421512fd563141dc64.png)

除了实时包之外，您还需要 SAP Enterprise 流包**ESP SP9**。

![安装细节](img/5d06b5447c597e1be204ec875b1809e3.png)

## 在实时流上创建基于时间的线路

如果与标准折线图相比数据存在中断，基于时间的折线图可以处理空值。

您的流数据源也已配置并连接到 ESP。

![流数据](img/6a9c2f32ddddc59df8320d2fd557f717.png)

将图表组件添加到设计工作室的编辑器区域。

![图表组件](img/0c82d8a46c6e0e3f996685fc7e17b7a7.png)

将数据源拖到图表中，如下图所示。

![拖动数据源](img/3e686d1c5e3f1014ceaa722ac6c13a6d.png)

您可以转到图表类型，从下拉列表中选择其他图表。

![附加图表](img/eca5530594fbb3e2abce12532615ae31.png)