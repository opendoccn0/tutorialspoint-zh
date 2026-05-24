# Framework7 - 侧面板

* * *

## 描述

侧面*板*移动到屏幕的左侧或右侧以显示内容。Framework7 允许您在应用程序中包含最多 2 个面板（右侧面板和左侧面板）。*您需要在<body>*的开头添加面板，然后通过应用以下列出的类来选择打开效果 -

*   **panel-reveal** - 这将使整个应用程序的内容移出。

*   **panel-cover** - 这将使面板覆盖在应用程序的内容上。

例如，以下代码显示了如何使用上述类 -

```
<body>
   <!-- First add Panel's overlay which will overlays app while panel is opened -->
   <div class = "panel-overlay"></div>

   <!-- Left panel -->
   <div class = "panel panel-left panel-cover">
      panel's content
   </div>

   <!-- Right panel -->
   <div class = "panel panel-right panel-reveal">
      panel's content
   </div>

</body>     

```

下表显示了 Framework77 支持的面板类型 -

| 序列号 | 类型和描述 |
| 1 | [打开和关闭面板](/framework7/sidepanels_open_close.htm)添加面板和效果后，我们需要添加*打开*和*关闭*面板的功能。 |
| 2 | [小组活动](/framework7/sidepanels_events.htm)要检测用户如何与面板交互，您可以使用面板事件。 |
| 3 | [通过滑动打开面板](/framework7/sidepanels_swipe.htm)*Framework7为您提供了通过滑动手势*打开面板的功能。 |
| 4 | [面板已打开？](/framework7/sidepanels_panel_opened.htm)**我们可以通过with-panel[position]-[effect]**规则来判断panel是否打开。 |