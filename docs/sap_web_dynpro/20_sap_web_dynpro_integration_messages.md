# SAP Web Dynpro - 集成消息

* * *

您可以使用消息管理器将消息集成到消息日志中。您可以使用 Web Dynpro 代码向导打开消息管理器。

您可以从工具栏打开 Web Dynpro 代码向导。当您的 ABAP 工作台处于更改模式或编辑视图或控制器时，它可用。

要将 ABAP 工作台设置为更改模式，请选择视图并转到更改上下文。

![改变](img/f4e29f7d17d436519a6cf4803f2773cf.png)

![更改视图](img/047b49e8ffe5d0ab2dab7c8623cb4e94.png)

您可以使用以下方法来触发消息 -

*   **IS_EMPTY** - 用于查询是否有任何消息。

*   **CLEAR_MESSAGES** - 用于删除所有消息。

*   **REPORT_ATTRIBUTE_ERROR_MESSAGE** - 用于向上下文属性报告 Web Dynpro 异常。

*   **REPORT_ATTRIBUTE_EXCEPTION** - 用于向上下文属性报告 Web Dynpro 异常。

*   **REPORT_ERROR_MESSAGE** - 用于报告带有可选参数的 Web Dynpro 消息。

*   **REPORT_EXCEPTION** - 用于报告可能返回的 Web Dynpro 异常。

*   **REPORT_FATAL_ERROR_MESSAGE** - 用于报告带有可选参数的致命 Web Dynpro 消息。

*   **REPORT_FATAL_EXCEPTION** - 用于报告致命的 Web Dynpro 异常。

*   **REPORT_SUCCESS** - 用于报告成功消息。

*   **REPORT_T100_MESSAGE** - 用于使用 T100 条目报告消息。

*   **REPORT_WARNING** - 用于报告警告。