# BackboneJS - 视图

视图用于反映“数据模型的外观”。它们向用户代表模型的数据。它们提供了向用户呈现模型数据背后的想法。它处理用户输入事件、绑定事件和方法、呈现模型或集合并与用户交互。

下表列出了可用于操作`BackboneJS-Views`的方法。

| 编号 | 方法与说明 |
| --- | --- |
| 1 | [`延长`](/backbonejs/view_extend.htm)它扩展了`Backbone.View`类来创建自定义视图类。 |
| 2 | [`初始化`](/backbonejs/view_initialize.htm)它使用`new`关键字实例化视图。 |
| 3 | [`埃尔`](/backbonejs/view_el.htm)它定义哪个元素用作视图引用。 |
| 4 | [`$el`](/backbonejs/view_dollar-el.htm)它代表视图元素的jQuery对象。 |
| 5 | [`设置元素`](/backbonejs/view_setelement.htm)它将现有DOM元素指定为不同的DOM元素。 |
| 6 | [`属性`](/backbonejs/view_attributes.htm)它们可以用作视图类上的DOM元素属性。 |
| 7 | [`$(jQuery)`](/backbonejs/view_dollar(jquery).htm)它用作包含`$`函数并在视图元素内运行查询的选择器。 |
| 8 | [`模板`](/backbonejs/view_template.htm)在渲染视图时，模板创建可重用的标记副本并提供对实例数据的访问。 |
| 9 | [`使成为`](/backbonejs/view_render.htm)它包含渲染模板的逻辑。 |
| 10 | [`消除`](/backbonejs/view_remove.htm)从DOM中删除视图。 |
| 11 | [`委托事件`](/backbonejs/view_delegateevents.htm)使用回调方法将元素绑定到指定的DOM元素以处理事件。 |
| 12 | [`取消委托事件`](/backbonejs/view_undelegateevents.htm)它从视图中删除委托事件。 |