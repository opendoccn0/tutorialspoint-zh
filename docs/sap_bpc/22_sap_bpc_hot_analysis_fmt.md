# SAP BPC - 热点分析

* * *

热分析用于建立到另一个报表或另一个报表中的单元格的热链接。BPC 应用程序集和 AP Shell 使用 `EvHOT` 函数来提供称为“热分析”的示例报告。用户使用热链接进行临时报告，也用于流程选择器报告。

这用于在不同应用程序中的报告之间切换。

## `EvHOT` 函数语法

```
EvHOT(AppName,ReportName,DisplayName,Member1,Member2,Member3,Member4, …………………., Member N)
```

您必须在 `EvHOT` 函数中传递以下参数。

- `AppName` - 这是应用程序的名称。请注意，在BPC系统中，Workbook Option中有一个设置，可以让系统记住当前视图。默认情况下，此设置处于禁用状态。在这种情况下，如果您使用 `EvHOT` 切换到新应用程序，它会更改工作簿当前视图中的应用程序，并且您在此会话中访问的其他报表会尝试从该应用程序获取数据。

  如果启用此选项，则在将焦点切换到工作簿时，当前视图将恢复为工作簿的应用程序设置。

- `ReportName` - 这是报告的名称。BPC 报告的根目录是给定应用程序的向导目录。

  创建报告时 - 使用 eTools → 保存模板库选项。

- `DisplayName` - 用户单击以转到指定报告位置的文本。

- `Member1-Member N` - 这代表 CurrentView 成员。您可以在此处指定任意数量的成员。

## `EvHOT` 语法示例

```
EvHot("Finance","Report2","2010 Quarter 2","2010.Q2")
```

**注意**- 此报告应存储在`\Reports\Wizard`文件夹中。确切的路径是报告向导文件夹 -

`..\Data\Webfolders\ApShellCopy\PLANNING\eExcel\Reports\Wizard`

如果是新报告，您还必须在 BPC 管理客户端中增加模板版本。