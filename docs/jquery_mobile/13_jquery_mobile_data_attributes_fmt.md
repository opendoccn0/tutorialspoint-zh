# jQuery Mobile - 数据属性

## 按钮

它使用`ui-btn`类指定一个可单击的按钮，其中包含文本或图像等内容。它在 1.4 版本中已弃用。使用`ui-btn`属性而不是使用`data-role = "button"`属性。

下表列出了与数据属性一起使用的按钮元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-corners** 它定义按钮是否应包含圆角。 | true &#124; false |
| 2 | **data-icon** 它定义了按钮的图标。 | 默认是没有图标的 |
| 3 | **data-iconpos** 它定义了图标的位置。 | left&#124; right&#124; top &#124; bottom |
| 4 | **data-iconshadow** 它定义按钮的图标是否应包含阴影。 | true &#124; false |
| 5 | **data-inline** 它定义按钮是否应该内联。 | true &#124; false |
| 6 | **data-mini** 它定义按钮是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 7 | **data-shadow** 它定义按钮是否应包含阴影。 | true &#124; false |
| 8 | **data-theme** 它显示按钮的主题颜色。 | 字母 (a-z) |

## 复选框

下表列出了与`type = "checkbox"`一起使用的复选框元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-mini** 它定义复选框是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 2 | **data-role** 它停止将复选框样式设置为按钮。 | none |
| 3 | **data-theme** 它显示复选框的主题颜色。 | 字母 (a-z) |

## 可折叠

下表列出了与`data-role = "collapsible"`属性一起使用的可折叠元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-collapsed** 它指示内容是否应该关闭或展开。 | true &#124; false |
| 2 | **data-collapsed-hint-text** 它使用屏幕阅读器软件向用户显示反馈。 | 默认是折叠内容 |
| 3 | **data-collapsed-icon** 它定义了可折叠按钮的图标。 | 默认图标是“加号” |
| 4 | **data-content-theme** 它显示可折叠内容的主题颜色。 | 字母 (a-z) |
| 5 | **data-expanded-hint-text** 它使用屏幕阅读器软件向用户显示反馈。 | 默认是展开内容 |
| 6 | **data-expanded-icon** 当您展开内容时，它会显示可折叠按钮。 | 默认图标是“减号” |
| 7 | **data-iconpos** 它定义了图标的位置。 | left&#124; right&#124; top &#124; bottom |
| 8 | **data-inset** 它定义可折叠按钮是否应显示圆角和边距。 | true &#124; false |
| 9 | **data-mini** 它定义可折叠按钮是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 10 | **data-theme** 它显示可折叠按钮的主题颜色。 | 字母 (a-z) |

## 折叠套装

下表列出了与`data-role = "collapsibleset"`属性一起使用的可折叠集元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-collapsed-icon** 它定义了可折叠按钮的图标。 | 默认图标是“加号” |
| 2 | **data-content-theme** 它显示可折叠内容的主题颜色。 | 字母 (a-z) |
| 3 | **data-expanded-icon** 当您展开内容时，它会显示可折叠按钮。 | 默认图标是“减号” |
| 4 | **data-iconpos** 它定义了图标的位置。 | left&#124; right&#124; top &#124; bottom |
| 5 | **data-inset** 它定义可折叠按钮是否应显示圆角和边距。 | true &#124; false |
| 6 | **data-mini** 它定义可折叠按钮是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 7 | **data-theme** 它显示可折叠按钮的主题颜色。 | 字母 (a-z) |

## 控制组

下表列出了与`data-role = "controlgroup"`属性一起使用的 Controlgroup 元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-exclude-invisible** 它定义是否在圆角分配中排除不可见的子项。 | true &#124; false |
| 2 | **data-mini** 它定义组是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 3 | **data-theme** 它显示控件组的主题颜色。 | 字母 (a-z) |
| 4 | **data-type** 它指示该组是否应以水平或垂直格式显示。 | horizontal&#124; vertical |

## 对话

下表列出了与`data-dialog="true"`属性一起使用的对话框元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-close-btn** 它定义关闭按钮的位置。 | left&#124; right&#124; none |
| 2 | **data-close-btn-text** 它定义关闭按钮的文本。 | 文本 |
| 3 | **data-corners** 它定义对话框是否应显示圆角。 | true &#124; false |
| 4 | **data-dom-cache** 它指示是否必须清除各个页面的 DOM 缓存。 | true &#124; false |
| 5 | **data-overlay-theme** 它定义对话框页面的覆盖颜色。 | 字母 (a-z) |
| 6 | **data-theme** 它定义对话框页面的主题颜色。 | 字母 (a-z) |
| 7 | **data-title** 它定义对话框页面的标题。 | 文本 |

## 强化

下表列出了与`data-enhance="false"` 或 `data-ajax = "false"`属性一起使用的增强元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-enhance** 您可以通过将此属性设置为“true”来设置页面样式。如果设置为“false”，则无法设置页面样式。 | true &#124; false |
| 2 | **data-ajax** 它指示页面是否必须从 Ajax 加载。 | true &#124; false |

## 固定工具栏

下表列出了与`data-position = "fixed"`属性一起使用的工具栏元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-disable-page-zoom** 它定义用户是否能够缩放/缩放页面。 | true &#124; false |
| 2 | **data-fullscreen** 它定义工具栏必须位于顶部和/或底部。 | true &#124; false |
| 3 | **data-tap-toggle** 它指示用户是否可以在点击时切换工具栏可见性。 | true &#124; false |
| 4 | **data-transition** 当您点击或单击元素时，它会显示过渡效果。 | slide&#124; fade&#124; none |
| 5 | **data-update-page-padding** 它通过使用调整大小、转换和更新布局事件来更新页面的填充。 | true &#124; false |
| 6 | **data-visible-on-page-show** 它定义显示父页面时工具栏的可见性。 | true &#124; false |

## 翻转拨动开关

下表列出了与`data-role = "flipswitch"`属性一起使用的翻转切换元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-mini** 它定义开关是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 2 | **data-on-text** 它定义了翻转开关上的“on”文本。 | 默认为“开” |
| 3 | **data-off-text** 它定义了翻转开关上的“关闭”文本。 | 默认为“关闭” |

## 页脚

下表列出了与`data-role="footer"`属性一起使用的页脚元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-id** 它定义了唯一的 ID。 | 文本 |
| 2 | **data-position** 它定义页脚是否应位于底部或与页面内容内联。 | inline&#124; fixed |
| 3 | **data-fullscreen** 它定义页脚是否应位于底部并位于页面内容上方。 | true &#124; false |
| 4 | **data-theme** 它定义页脚的主题颜色。 | 字母 (a-z) |

## 标头

下表列出了与`data-role = "header"`属性一起使用的标头元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-id** 它定义了唯一的 ID。 | 文本 |
| 2 | **data-position** 它定义标题是否应位于底部或与页面内容内联。 | inline&#124; fixed |
| 3 | **data-fullscreen** 它定义标题是否应位于底部并位于页面内容上方。 | true &#124; false |
| 4 | **data-theme** 它定义标题的主题颜色。 | 字母 (a-z) |

## 输入

下表列出了与`type = "text|search|etc"`属性一起使用的输入元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-clear-btn** 它定义输入元素是否应包含清除按钮。 | true &#124; false |
| 2 | **data-clear-btn-text** 它定义清除按钮的文本。 | 文本 |
| 3 | **data-mini** 它定义输入是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 4 | **data-role** 它停止将输入或文本区域设置为按钮。 | none |
| 5 | **data-theme** 它定义输入元素的主题颜色。 | 字母 (a-z) |

## 关联

下表列出了 jQuery Mobile 使用的链接元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-ajax** 它指示页面是否必须通过 Ajax 加载。 | true &#124; false |
| 2 | **data-direction** 它用于反向转换。 | reverse |
| 3 | **data-dom-cache** 它指示页面的 jQuery DOM 缓存是否必须清除。 | true &#124; false |
| 4 | **data-prefetch** 它用于将页面预取到 DOM 中。 | true &#124; false |
| 5 | **data-rel** 它指定链接的Behave。 | back &#124; dialog&#124; external&#124; popup |
| 6 | **data-transition** 它定义从一个页面到另一页面的转换。 | fade&#124; flip&#124; flow&#124; pop &#124; slide&#124; slidefade&#124; slideup &#124; slidedown&#124; turn&#124; none |
| 7 | **data-position-to** 它定义了弹出框的位置。 | origin &#124; jQuery selector &#124; window |

## 列表

下表显示了与`data-role = "listview"`属性一起使用的列表元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-autodividers** 它会自动划分列表。 | true &#124; false |
| 2 | **data-count-theme** 它定义了计数元素的主题颜色。 | 字母 (a-z) |
| 3 | **data-divider-theme** 它定义列表分隔符的主题颜色。 | 字母 (a-z) |
| 4 | **data-filter** 它用于过滤搜索框中的列表值。 | true &#124; false |
| 5 | **data-filter-placeholder** 它定义了搜索框中的一些文本。 | 文本 |
| 6 | **data-filter-theme** 它定义搜索过滤器的主题颜色。 | 字母 (a-z) |
| 7 | **data-icon** 它提供列表的图标。 | 默认是没有图标的 |
| 8 | **data-inset** 它定义列表是否应显示圆角和边距。 | true &#124; false |
| 9 | **data-split-icon** 它定义了拆分按钮的图标。 | 默认图标是“arrow-r” |
| 10 | **data-split-theme** 它定义了分割按钮的主题颜色。 | 字母 (a-z) |
| 11 | **data-theme** 它定义列表的主题颜色。 | 字母 (a-z) |

## 项目清单

下表显示了与`data-role = "listview"`属性一起使用的列表项元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-filtertext** 它用于使用搜索框中的文本过滤列表值。 | 文本 |
| 2 | **data-icon** 它提供列表项的图标。 | 默认是没有图标的 |
| 3 | **data-role** 它定义列表项的分隔符。 | list-divider |
| 4 | **data-theme** 它定义列表项的主题颜色。 | 字母 (a-z) |

## 导航栏

下表列出了与`data-role = "navbar"`属性一起使用的导航栏元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-icon** 它提供列表项的图标。 | 默认是没有图标的 |
| 2 | **data-iconpos** 它定义了图标的位置。 | left&#124; right&#124; top &#124; bottom&#124; notext |

## 页

下表列出了与`data-role = "page"`属性一起使用的页面元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-dom-cache** 它指示是否必须清除各个页面的 DOM 缓存。 | true &#124; false |
| 2 | **data-overlay-theme** 它定义对话框页面的覆盖颜色。 | 字母 (a-z) |
| 3 | **data-theme** 它定义页面的主题颜色。 | 字母 (a-z) |
| 4 | **data-title** 它提供页面的标题。 | 默认是没有图标的 |
| 5 | **data-url** 它用于更新 URL。 | URL |

## 弹出窗口

下表列出了与`data-role = "popup"`属性一起使用的弹出元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-corners** 它定义弹出窗口是否应显示圆角和边距。 | true &#124; false |
| 2 | **data-dismissible** 它定义是否应通过单击外部来关闭弹出窗口。 | true &#124; false |
| 3 | **data-history** 它定义弹出窗口在打开时是否应显示项目的历史记录。 | true &#124; false |
| 4 | **data-overlay-theme** 它定义了弹出框的覆盖颜色。 | 字母 (a-z) |
| 5 | **data-shadow** 它显示弹出框的阴影。 | true &#124; false |
| 6 | **data-theme** 它定义弹出框的主题颜色。 | 字母 (a-z) |
| 7 | **data-tolerance** 它定义了窗口的边缘。 | 30, 15, 30, 15 |

## 单选按钮

下表列出了与`type = "radio"`属性一起使用的单选按钮元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-mini** 它定义按钮是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 2 | **data-role** 它停止将单选按钮的样式设置为增强按钮。 | none |
| 3 | **data-theme** 它定义单选按钮的主题颜色。 | 字母 (a-z) |

## 选择

下表列出了 jQuery Mobile 使用的选择元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-icon** 它提供选择元素的图标。 | 默认为“arrow-d” |
| 2 | **data-iconpos** 它定义了图标的位置。 | left&#124; right&#124; top &#124; bottom |
| 3 | **data-inline** 它定义按钮是否应该内联。 | true &#124; false |
| 4 | **data-mini** 它定义 select 是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 5 | **data-native-menu** 当设置为 false 时，它使用自定义菜单。 | true &#124; false |
| 6 | **data-overlay-theme** 它定义自定义选择菜单的覆盖颜色。 | 字母 (a-z) |
| 7 | **data-placeholder** 用于设置非原生select的选项元素。 | true &#124; false |
| 8 | **data-role** 它停止将选择元素的样式设置为按钮。 | none |
| 9 | **data-theme** 它显示所选元素的主题颜色。 | 字母 (a-z) |

## 滑块

下表列出了与`type = "range"`属性一起使用的滑块元素。

| 序号 | 数据属性和描述 | 价值 |
| :--- | :--- | :--- |
| 1 | **data-highlight** 它突出显示滑块。 | true &#124; false |
| 2 | **data-mini** 它定义滑块是否应以较小尺寸或常规尺寸显示。 | true &#124; false |
| 3 | **data-role** 它停止将滑块控件的样式设置为按钮。 | none |
| 4 | **data-theme** 它显示滑块控件的主题颜色。 | 字母 (a-z) |
| 5 | **data-track-theme** 它显示滑块轨道的主题颜色。 | 字母 (a-z) |