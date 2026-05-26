# SAP BPC - Park N Go

---

使用 Park N Go 功能，您可以锁定 BPC 报告并将其本地保存在您的系统上，以及通过电子邮件将报告发送给无法访问 BPC 系统的人员。

如果您不使用正确的设置或顺序保存报告，则会在报告中出现错误，导致报告无法使用。您可以使用 Park n Go 功能来正常工作。

以下是使用 Park n Go 时应遵循的步骤 -

登录 BPC Excel 并打开您要停放的报表。转到保存 → 保存我的报告。

![BPC 卓越](img/0a11ef1ef8abd8d3db4b6d5424da5734.png)

您将看到一个对话框，询问您是否要在保存报告之前锁定报告。选择“是”。

![BPC 卓越](img/4faa11a87ca65220bc801162efede462.png)

在下一个窗口中，您将收到一条消息 - 为活动工作簿选择 Park n Go 状态，其中有四个选项。

![BPC 卓越](img/d3fe882833727221711333b56706d81c.png)

单击“确定”后，报告将闪烁，您将看到“另存为”选项。您可以将 Excel 报告保存到您想要保存的位置。

此选项允许您在 Excel 中打开报告，所有数据将正确显示在报告中。

```excel
If Range(“Save”).Value = “Park” Then
    ‘Save to local directory
    ChDir “C:\park”
    ActiveWorkbook.SaveAs Filename:=”C:\park\” & Range(“ParkID”).Value & “.xlsm”, FileFormat:=xlOpenXMLWorkbookMacroEnabled, CreateBackup:=False
Else
    ‘Save to network drive
    ChDir “P:\”
    ActiveWorkbook.SaveAs Filename:=”P:\” & Range(“ParkID”).Value & “.xlsm”, FileFormat:=xlOpenXMLWorkbookMacroEnabled, CreateBackup:=False
End If
```