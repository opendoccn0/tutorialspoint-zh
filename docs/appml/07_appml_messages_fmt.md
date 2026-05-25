# AppML - 消息

---

每当 AppML 执行任何操作时，它都会通过 `$application` 对象向控制器发送信号。`$application.message` 属性描述了应用程序状态，我们可以采取相应的行动。例如：

```javascript
function studentController($appml) {
   if ($appml.message == "ready") {alert ("Application loaded.");}
}
```

## 消息

以下是 AppML 发送到控制器的消息类型。

| No. | 消息和描述 |
| --- | --- |
| 1 | [准备好](/appml/appml_ready.htm) 当 AppML 初始化并准备好加载数据时，将发送就绪消息。 |
| 2 | [已加载](/appml/appml_loaded.htm) 当 AppML 完全加载并准备好显示数据时，将发送加载消息。 |
| 3 | [展示](/appml/appml_display.htm) 在 AppML 显示数据之前发送显示消息。 |
| 4 | [完毕](/appml/appml_done.htm) 当 AppML 显示数据时，将发送完成消息。 |

## AppML 属性

以下是重要的 AppML 属性的列表。

| No. | 属性及描述 |
| --- | --- |
| 1 | `$appml.message` - 表示 AppML 应用程序的当前状态。 |
| 2 | `$appml.display.name` - 表示将要显示的数据项的名称。 |
| 3 | `$appml.display.value` - 表示即将显示的数据项的值。 |
| 4 | `$appml.error.number` - 错误号 |
| 5 | `$appml.error.description` - 错误描述 |