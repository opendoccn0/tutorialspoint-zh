# Selenium - Selenese 命令

* * *

命令是指 Selenium 必须执行的操作，selenium 中的命令分为三种类型。单击其中每一项即可了解有关命令的更多信息。

*   [行动](/selenium/selenium_commands_actions.htm)

*   [配件](/selenium/selenium_commands_accessors.htm)

*   [断言](/selenium/selenium_commands_assertions.htm)

## 定位器

元素定位器帮助 Selenium 识别命令引用的 HTML 元素。所有这些定位器都可以借助 Mozilla 的 FirePath 和 FireBug 插件来识别。详细信息请参阅环境设置章节。

*   **identifier = id**选择指定“id”属性的元素，如果没有匹配，则选择第一个@name属性为id的元素。

*   **id = id**选择具有指定“id”属性的元素。

*   **name = name**选择第一个具有指定“name”属性的元素

*   **dom = javascriptExpression** Selenium 通过评估指定的字符串来查找元素，该字符串允许我们使用 JavaScript 遍历 HTML 文档对象模型。用户无法返回值，但可以将其计算为块中的表达式。

*   **xpath = xpathExpression**使用 XPath 表达式定位元素。

*   **link = textPattern**选择包含与指定模式匹配的文本的链接元素（在锚标记内）。

*   **css = cssSelectorSyntax**使用 css 选择器选择元素。