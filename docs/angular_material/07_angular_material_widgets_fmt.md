# Angular 材质 - 小部件

Angular Material 提供了丰富的 UI 小部件库。这允许用户与应用程序具有高级交互能力。

下表列出了一些重要的小部件及其描述 -

| 序号 | 小部件和描述 |
| :--- | :--- |
| 1 | [按钮](/angular_material/angular_material_buttons.htm) `md-button` 是一个 Angular 指令，是一个具有可选墨迹波纹的按钮指令（默认情况下启用）。如果提供了 `href` 或 `ng-href` 属性，则该指令充当锚元素。 |
| 2 | [复选框](/angular_material/angular_material_checkboxes.htm) `md-checkbox` 是一个 Angular 指令，用作复选框控件。 |
| 3 | [内容](/angular_material/angular_material_content.htm) `md-content` 是一个 Angular 指令，是一个容器元素，用于可滚动内容。可以添加 `layout-padding` 属性来填充内容。 |
| 4 | [日期选择器](/angular_material/angular_material_datepicker.htm) `md-datepicker` 是一个 Angular 指令，是一个用于选择日期的输入控件。它还支持 `ngMessages` 进行输入验证。 |
| 5 | [对话框](/angular_material/angular_material_dialogs.htm) `md-dialog` 是一个 Angular 指令，是一个容器元素，用于显示对话框。它的元素 `md-dialog-content` 包含对话框的内容，`md-dialog-actions` 负责对话框操作。`mdDialog` 是一项 Angular 服务，它在应用程序上打开一个对话框，让用户了解情况并帮助他们做出决策。 |
| 6 | [分频器](/angular_material/angular_material_divider.htm) `md-divider` 是一个 Angular 指令，是一个规则元素，用于显示轻量级规则，以对列表和页面布局中的内容进行分组和划分。 |
| 7 | [列表](/angular_material/angular_material_list.htm) `md-list` 是一个 Angular 指令，是一个容器组件，其中包含 `md-list-item` 元素作为子元素。`md-list-item` 指令是 `md-list` 容器的行项目的容器组件。CSS 类 `md-2-line` 和 `md-3-line` 可以添加到 `md-list-item` 中，以分别增加行高 22px 和 40px。 |
| 8 | [菜单](/angular_material/angular_material_menu.htm) `md-menu` 是一个 Angular 指令，是一个在执行操作的上下文中显示附加选项的组件。`md-menu` 有两个子元素。第一个元素是触发元素，用于打开菜单。第二个元素是 `md-menu-content`，表示菜单打开时菜单的内容。`md-menu-content` 通常携带菜单项作为 `md-menu-item`。 |
| 9 | [菜单栏](/angular_material/angular_material_menubar.htm) `md-menu-bar` 是一个用于保存多个菜单的容器组件。菜单栏有助于创建操作系统提供的菜单效果。 |
| 10 | [进度条](/angular_material/angular_material_progressbars.htm) `md-progress-circular` 和 `md-progress-linear` 是 Angular 进度指令，用于显示应用程序中的加载内容消息。 |
| 11 | [单选按钮](/angular_material/angular_material_radiobuttons.htm) `md-radio-group` 和 `md-radio-button` Angular 指令用于在应用程序中显示单选按钮。`md-radio-group` 是 `md-radio-button` 元素的分组容器。 |
| 12 | [选择](/angular_material/angular_material_selects.htm) `md-select` 是一个 Angular 指令，用于显示由 `ng-model` 限制的选择框。 |
| 13 | [工厂工具栏](/angular_material/angular_material_fabtoolbars.htm) `md-fab-toolbar` 是一个 Angular 指令，用于显示元素工具栏或按钮，以便快速访问常用操作。 |
| 14 | [滑块](/angular_material/angular_material_sliders.htm) `md-slider` 是一个 Angular 指令，用于显示范围组件。它有两种模式 - <br> *   **正常** - 用户可以在广泛的值之间滑动。默认。<br> *   **离散** - 用户可以在选定值之间滑动。要启用离散模式，请使用 `md-discrete` 和 `step` 属性。 |
| 15 | [选项卡](/angular_material/angular_material_tabs.htm) `md-tabs` 和 `md-tab` Angular 指令用于在应用程序中显示选项卡。`md-tabs` 是 `md-tab` 元素的分组容器。 |
| 16 | [工具栏](/angular_material/angular_material_toolbars.htm) `md-toolbar` 是一个 Angular 指令，用于显示工具栏，该工具栏通常是内容上方的区域，用于显示标题和相关按钮。 |
| 17 | [工具提示](/angular_material/angular_material_tooltips.htm) Angular Material 提供了各种特殊方法来向用户显示不显眼的工具提示。Angular Material 提供了为它们指定方向的方法，并且 `md-tooltip` 指令用于显示工具提示。每当用户聚焦、悬停或触摸父组件时，工具提示就会激活。 |
| 18 | [薯片](/angular_material/angular_material_chips.htm) `md-chips` 是一个 Angular 指令，用作称为芯片的特殊组件，可用于表示一小组信息，例如联系人、标签等。自定义模板可用于呈现芯片的内容。这可以通过指定具有自定义内容的 `md-chip-template` 元素作为 `md-chips` 的子元素来实现。 |
| 19 | [接触式芯片](/angular_material/angular_material_contactchips.htm) `md-contact-chips` 是一个 Angular 指令，是基于 `md-chips` 构建的输入控件，并使用 `md-autocomplete` 元素。联系人芯片组件接受查询表达式，该表达式返回可能的联系人列表。用户可以选择其中之一并将其添加到可用芯片列表中。 |