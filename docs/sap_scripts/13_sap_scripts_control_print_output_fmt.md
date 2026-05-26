# SAP 脚本 - 控制打印输出

* * *

要控制文档的打印输出，您可以使用功能模块传递不同的参数 - `PRINT_TEXT` 和 `OPEN_FORM`。`PRINT_TEXT` 功能模块用于为输出设备准备参数 `HEADER` 和 `LINES` 中指定的文本模块并将其输出。打印的输出格式取自文本标题中的 `TDSTYLE` 和 `TDFORM` 字段。

您还可以使用 `TDPREVIEW` 字段以打印格式查看屏幕上的显示。您可以使用多个字段来控制打印输出。

| TD页SLCT | SAPscript：选择打印页面 |
| :--- | :--- |
| `TDPREVIEW` | SAPscript：显示打印视图 |
| `TDNOPREV` | SAPscript：禁用打印视图 |
| `TDPRINT` | SAPscript：从打印视图中禁用打印 |
| `HEADER` | SAPscript：输出选择屏幕中标题行的文本 |
| `TDPROGRAM` | SAPscript：用于替换符号的程序名称 |
| `TIMETEST` | SAPscript：测试打印输出 |
| `TDIEXIT` | SAPscript：打印后立即返回 |
| `TDGETTOTF` | SAPscript：返回OTF表，无打印输出 |
| `TDSCRNPOS` | SAPscript：OTF在屏幕上的显示位置 |

| `TIMETEST` | Spool：输出设备的名称 |
| :--- | :--- |
| `PRTTECH` | Spool：设备类型名称 |
| `TDCOPY` | 假脱机：份数 |
| `TDNEWID` | 假脱机：新请求 |
| `TDIMMED` | 假脱机：立即打印请求 |
| `TIMEDLT` | 假脱机：打印后删除请求 |
| `TDLIFETIME` | Spool：请求的保留时间 |
| `TDDATASET` | 假脱机：请求的标识 |
| `TDSUFFIX1` | Spool：请求的后缀1 |
| `TDSUFFIX2` | Spool：请求的后缀2 |
| `TDARMD` | 假脱机：存档模式 |
| `TDOVRALL` | 假脱机：打印封面页 |
| `TDCOVTLE` | 假脱机：封面页：标题文本 |
| `TDCOVNAM` | 假脱机：封面页：收件人姓名 |
| `TDCOVDEP` | 假脱机：封面页：部门名称 |

## 关键功能模块

以下是可用于控制打印输出的关键功能模块 -

### `TDPREVIEW`

这用于在打印输出之前在屏幕上显示输出。该功能模块始终创建 SPOOL 请求，并且不会在后台处理中进行解释。

*   **'X'** - 需要打印视图

*   **' '** - 不需要打印视图

### `TDPAGESEL`

该功能模块可用于选择打印输出中要打印的页面。您可以选择单个页面或一系列页面，也可以选择组合。当您不选择页码字段时，将打印所有页面。

请注意，此处的页码显示 SAPscript 打印输出的物理页，而不是表单中的逻辑页码。

*   **2** - 这将打印单独的页码 2

*   **1-5** - 这将打印所有页面 1 到 5，包括两页

*   **2-** - 这将打印从第 2 页到末尾的所有页面

要组合这些值，您可以在这些值之间放置逗号以使用组合。`2, 1-5, 2-`

### `TDHEADER`

该功能模块用于选择打印选择标题行的文本。

### `TIMETEST`

该功能模块用于确定是立即发送 SPOOL 请求还是要在夜间打印。

*   **'IMM'** - 立即发送 SPOOL 请求

*   **'NIG'** - 在夜间发送请求

当该字段未选择任何值时，系统默认将其视为 `IMM`。