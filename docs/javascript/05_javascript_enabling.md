# 在浏览器中启用 JavaScript

* * *

所有现代浏览器都内置了对 JavaScript 的支持。通常，您可能需要手动启用或禁用此支持。本章介绍了在 Internet Explorer、Firefox、chrome 和 Opera 等浏览器中启用和禁用 JavaScript 支持的过程。

## Internet Explorer 中的 JavaScript

以下是在 Internet Explorer 中打开或关闭 JavaScript 的简单步骤 -

*   从菜单中选择**“工具”→“Internet 选项” 。**

*   从对话框中选择**安全选项卡。**

*   单击**自定义级别**按钮。

*   向下滚动直到找到**脚本**选项。

*   选择**“活动脚本”下的***“启用*”单选按钮。

***   最后点击确定就出来了** 

 **要在 Internet Explorer 中禁用 JavaScript 支持，您需要选择“**活动脚本”下的****“禁用**”单选按钮。

 **## 火狐浏览器中的 JavaScript

以下是在 Firefox 中打开或关闭 JavaScript 的步骤 -

*   打开一个新选项卡 →在地址栏中输入**about:config 。**

*   然后你会发现警告对话框。选择**我会小心的，我保证！**

*   然后您将在浏览器中找到**配置选项**列表。

*   在搜索栏中，输入**javascript.enabled**。

*   在那里，您将找到启用或禁用 javascript 的选项，方法是右键单击该选项的值 →**选择“切换”**。

如果 javascript.enabled 为 true；**单击Toogle**后它会转换为 false 。如果 JavaScript 被禁用；单击切换后会启用它。

## Chrome 中的 JavaScript

以下是在 Chrome 中打开或关闭 JavaScript 的步骤 -

*   单击浏览器右上角的 Chrome 菜单。

*   选择**“设置”**。

*   单击页面末尾的**显示高级设置。**

*   在**“隐私”**部分下，单击“内容设置”按钮。

*   在“Javascript”部分中，选择“不允许任何站点运行 JavaScript”或“允许所有站点运行 JavaScript（推荐）”。

## Opera 中的 JavaScript

以下是在 Opera 中打开或关闭 JavaScript 的步骤 -

*   从菜单中选择**“工具”→“首选项” 。**

*   从对话框中选择**高级选项。**

*   从列出的项目中选择**内容。**

*   选择**启用 JavaScript**复选框。

*   最后点击确定就出来了。

要在 Opera 中禁用 JavaScript 支持，您不应选中**“启用 JavaScript”复选框**。

## 针对非 JavaScript 浏览器的警告

如果您必须使用 JavaScript 执行某些重要操作，则可以使用**<noscript>**标记向用户显示警告消息。

您可以在脚本块之后立即添加**noscript块，如下所示 -**

```
<html>
   <body>
      <script language = "javascript" type = "text/javascript">
         <!--
            document.write("Hello World!")
         //-->
      </script>

      <noscript>
         Sorry...JavaScript is needed to go ahead.
      </noscript>      
   </body>
</html>

```

现在，如果用户的浏览器不支持 JavaScript 或未启用 JavaScript，则来自 </noscript> 的消息将显示在屏幕上。****