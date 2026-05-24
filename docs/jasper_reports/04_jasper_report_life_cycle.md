# JasperReports - 生命周期

* * *

JasperReports 的主要目的是以简单灵活的方式创建面向页面、准备打印的文档。以下流程图描述了创建报告时的典型工作流程。

![贾斯珀生命周期](img/d8a1ed67a7f3b499ad1ac72e29fbab33.png)

如图所示，生命周期有以下不同的阶段 -

*   [设计报告](/jasper_reports/jasper_report_designs.htm)- 在此步骤中，我们创建 JRXML 文件，它是一个包含报告布局定义的 XML 文档。我们可以使用任何文本编辑器或[iReportDesigner](http://community.jaspersoft.com/wiki/ireport-designer-getting-started)来手动创建它。如果使用iReportDesigner，则以可视化方式设计布局，因此可以忽略JRXML的真实结构。

*   [编译报告](/jasper_reports/jasper_compiling_report_design.htm)- 在此步骤中，JRXML 被编译为名为 Jasper 文件 (*.jasper) 的二进制对象。此编译是出于性能原因而完成的。Jasper 文件是您需要随应用程序一起提供的文件，以便运行报告。

*   [执行报告（将数据填充到报告中）](/jasper_reports/jasper_filling_reports.htm) - 在此步骤中，应用程序中的数据将填充到编译的报告中。net.sf.jasperreports.engine.JasperFillManager 类提供了必要的函数来填充报告中的数据。将创建 Jasper 打印文件 (*.jrprint)，可用于打印或导出报告。

*   [将报告导出为所需格式](/jasper_reports/jasper_exporting_reports.htm)- 在此步骤中，我们可以使用 JasperExportManager 将上一步中创建的 Jasper 打印文件导出为任何格式。由于 Jasper 提供了多种形式的导出，因此使用相同的输入，我们可以创建数据的多种表示形式。

后续章节将详细概述上述每个步骤。