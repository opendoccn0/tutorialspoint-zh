# Ruby - Tk 指南

* * *

## 介绍

Ruby 的标准图形用户界面 (GUI) 是 Tk。Tk 最初是 John Ousterhout 开发的 Tcl 脚本语言的 GUI。

Tk 的独特之处在于它是唯一的跨平台 GUI。Tk 在 Windows、Mac 和 Linux 上运行，并在每个操作系统上提供本机外观。

基于 Tk 的应用程序的基本组件称为小部件。组件有时也称为窗口，因为在 Tk 中，“窗口”和“窗口小部件”经常互换使用。

Tk 应用程序遵循小部件层次结构，其中任意数量的小部件可以放置在另一个小部件内，并且这些小部件可以放置在另一个小部件内，如此无限。Tk 程序中的主小部件称为根小部件，可以通过创建 TkRoot 类的新实例来创建。

*   大多数基于 Tk 的应用程序都遵循相同的循环：创建小部件，将它们放置在界面中，最后将与每个小部件关联的事件绑定到方法。

*   共有三个几何管理器；*place、grid*和*pack*负责控制界面中每个小部件的大小和位置。

## 安装

Ruby Tk 绑定随 Ruby 一起分发，但 Tk 是单独安装的。[Windows 用户可以从ActiveState 的 ActiveTcl](http://aspn.activestate.com/ASPN/Downloads/ActiveTcl/)下载单击 Tk 安装。

Mac 和 Linux 用户可能不需要安装它，因为它很可能已经与操作系统一起安装，但如果没有，您可以下载预构建的软件包或从 Tcl Developer Xchange 获取源[代码](https://www.tcl.tk/software/tcltk/downloadnow84.tml)。

## 简单的 Tk 应用程序

Ruby/Tk 程序的典型结构是创建主窗口或**根**窗口（TkRoot 的实例），向其中添加小部件以构建用户界面，然后通过调用**Tk.mainloop**启动主事件循环。

传统的*你好，世界！*Ruby/Tk 的示例看起来像这样 -

```
require 'tk'

root = TkRoot.new { title "Hello, World!" }
TkLabel.new(root) do
   text 'Hello, World!'
   pack { padx 15 ; pady 15; side 'left' }
end
Tk.mainloop

```

*在这里，加载 tk 扩展模块后，我们使用TkRoot.new*创建根级框架。然后，我们创建一个*TkLabel*小部件作为根框架的子级，并为标签设置多个选项。最后，我们打包根框架并进入主 GUI 事件循环。

如果您运行此脚本，它将产生以下结果 -

![Ruby/Tk 你好世界](img/14424806f1055e200f199e3cd5bd5426.png)

## Ruby/Tk 小部件类

有一个各种 Ruby/Tk 类的列表，可用于使用 Ruby/Tk 创建所需的 GUI。

*   [TkFrame](/ruby/ruby_tk_frame.htm)创建和操作框架小部件。

*   [TkButton](/ruby/ruby_tk_button.htm)创建和操作按钮小部件。

*   [TkLabel](/ruby/ruby_tk_label.htm)创建和操作标签小部件。

*   [TkEntry](/ruby/ruby_tk_entry.htm)创建和操作条目小部件。

*   [TkCheckButton](/ruby/ruby_tk_checkbutton.htm)创建和操作检查按钮小部件。

*   [TkRadioButton](/ruby/ruby_tk_radiobutton.htm)创建和操作单选按钮小部件。

*   [TkListbox](/ruby/ruby_tk_listbox.htm)创建和操作列表框小部件。

*   [TkComboBox](/ruby/ruby_tk_combobox.htm)创建和操作列表框小部件。

*   [TkMenu](/ruby/ruby_tk_menu.htm)创建和操作菜单小部件。

*   [TkMenubutton](/ruby/ruby_tk_menubutton.htm)创建和操作菜单按钮小部件。

*   [Tk.messageBox](/ruby/ruby_tk_messagebox.htm)创建并操作消息对话框。

*   [TkScrollbar](/ruby/ruby_tk_scrollbar.htm)创建和操作滚动条小部件。

*   [TkCanvas](/ruby/ruby_tk_canvas.htm)创建和操作画布小部件。

*   [TkScale](/ruby/ruby_tk_scale.htm)创建和操作缩放小部件。

*   [TkText](/ruby/ruby_tk_text.htm)创建和操作文本小部件。

*   [TkToplevel](/ruby/ruby_tk_toplevel.htm)创建和操作顶级小部件。

*   [TkSpinbox](/ruby/ruby_tk_spinbox.htm)创建和操作 Spinbox 小部件。

*   [TkProgressBar](/ruby/ruby_tk_progressbar.htm)创建和操作进度栏小部件。

*   [对话框](/ruby/ruby_tk_dialogbox.htm)创建和操作对话框小部件。

*   [Tk::Tile::Notebook](/ruby/ruby_tk_notebook.htm)用笔记本隐喻在有限的空间内显示多个窗口。

*   [Tk::Tile::Paned](/ruby/ruby_tk_paned.htm)显示多个垂直或水平堆叠的子窗口。

*   [Tk::Tile::Separator](/ruby/ruby_tk_separator.htm)显示水平或垂直分隔条。

*   [Ruby/Tk 字体、颜色和图像](/ruby/ruby_tk_fonts_colors_images.htm)了解 Ruby/Tk 字体、颜色和图像

## 标准配置选项

所有小部件都有许多不同的配置选项，这些选项通常控制它们的显示方式或Behave方式。当然，可用的选项取决于小部件类。

以下是所有标准配置选项的列表，可适用于任何 Ruby/Tk 小部件。

 **| 先生。 | 选项和说明 |
| 1 | **activebackground** => 字符串指定绘制活动元素时要使用的背景颜色。如果鼠标光标位于元素上方并且按下鼠标按钮将导致发生某些操作，则该元素处于活动状态。您可以使用“红色”、“蓝色”、“粉色”、“黄色”等颜色名称。 |
| 2 | **activeborderwidth** => 整数指定一个非负值，指示围绕活动元素绘制的 3D 边框的宽度。 |
| 3 | **activeforeground** => 字符串指定绘制活动元素时要使用的前景色。 |
| 4 | **锚**=>字符串指定小部件中的信息（例如文本或位图）如何在小部件中显示。必须是值**n**、**ne**、**e**、**se**、**s**、**sw**、**w**、**nw**或**center**之一。例如，**nw**表示显示信息，使其左上角位于小部件的左上角。 |
| 5 | **背景或 bg** => 字符串指定显示小部件时使用的正常背景颜色。 |
| 6 | **位图** => 位图指定要在小部件中显示的位图。位图显示的确切方式可能会受到其他选项（例如锚定或对齐）的影响。 |
| 7 | **borderwidth 或 bd** => 整数指定一个非负值，指示围绕小部件外部绘制的 3D 边框的宽度。 |
| 8 | **复合**=> 字符串指定小部件是否应同时显示文本和位图/图像，如果是，则位图/图像应相对于文本放置在何处。必须是以下值之一： **none**、**bottom**、**top**、**left**、**right**或**center**。 |
| 9 | **光标**=>字符串指定用于小部件的鼠标光标。可能的值可以是“watch”、“arrow”等。 |
| 10 | **禁用前景** => 字符串指定绘制禁用元素时要使用的前景色。 |
| 11 | **导出选择**=> 布尔值Specifies whether or not a selection in the widget should also be the X selection. The value may have any of the **true**, **false**, **0**, **1**, **yes**, or **no**. If the selection is exported, then selecting in the widget deselects the current X selection, selecting outside the widget deselects any widget selection, and the widget will respond to selection retrieval requests when it has a selection. |
| 12 | **font** => StringSpecifies the font to use when drawing text inside the widget. |
| 13 | **foreground or fg** => StringSpecifies the normal foreground color to use when displaying the widget. |
| 14 | **highlightbackground** => StringSpecifies the color to display in the traversal highlight region when the widget does not have the input focus. |
| 15 | **highlightcolor** => StringSpecifies the color to use for the traversal highlight rectangle that is drawn around the widget when it has the input focus. |
| 16 | **highlightthickness** => IntegerSpecifies a non-negative value indicating the width of the highlight rectangle to draw around the outside of the widget when it has the input focus. |
| 17 | **image** => ImageSpecifies an image to display in the widget, which must have been created with an image create. Typically, if the image option is specified then it overrides other options that specify a bitmap or textual value to display in the widget; the image option may be reset to an empty string to re-enable a bitmap or text display. |
| 18 | **jump** => StringFor widgets with a slider that can be dragged to adjust a value, such as scrollbars and scales, this option determines when notifications are made about changes in the value. The option's value must be a boolean. If the value is false, updates are made continuously as the slider is dragged. If the value is true, updates are delayed until the mouse button is released to end the drag; at that point a single notification is made. |
| 19 | **justify** => StringWhen there are multiple lines of text displayed in a widget, this option determines how the lines line up with each other. Must be one of **left**, **center**, or **right**. **Left** means that the lines' left edges all line up, **center** means that the lines' centers are aligned, and **right** means that the lines' right edges line up. |
| 20 | **offset** => StringSpecifies the offset of tiles (see also **tile** option). It can have two different formats **offset x,y** or **offset side**, where side can be **n**, **ne**, **e**, **se**, **s**, **sw**, **w**, **nw**, or **center**. |
| 21 | **orient** => StringFor widgets that can lay themselves out with either a horizontal or vertical orientation, such as scrollbars, this option specifies which orientation should be used. Must be either **horizontal** or **vertical** or an abbreviation of one of these. |
| 22 | **padx** => IntegerSpecifies a non-negative value indicating how much extra space to request for the widget in the X-direction. |
| 23 | **pady** => IntegerSpecifies a non-negative value indicating how much extra space to request for the widget in the Y-direction. |
| 24 | **relief** => IntegerSpecifies the 3-D effect desired for the widget. Acceptable values are **raised**, **sunken**, **flat**, **ridge**, and **groove**. |
| 25 | **repeatdelay** => IntegerSpecifies the number of milliseconds a button or key must be held down before it begins to auto-repeat. Used, for example, on the up- and down-arrows in scrollbars. |
| 26 | **repeatinterval** => IntegerUsed in conjunction with **repeatdelay**: once auto-repeat begins, this option determines the number of milliseconds between auto-repeats |
| 27 | **selectbackground** => StringSpecifies the background color to use when displaying selected items. |
| 28 | **selectborderwidth** => IntegerSpecifies a non-negative value indicating the width of the 3-D border to draw around selected items. |
| 29 | **selectforeground** => StringSpecifies the foreground color to use when displaying selected items. |
| 30 | **setgrid** => BooleanSpecifies a boolean value that determines whether this widget controls the resizing grid for its top-level window. This option is typically used in text widgets, where the information in the widget has a natural size (the size of a character) and it makes sense for the window's dimensions to be integral numbers of these units. |
| 31 | **takefocus** => IntegerProvides information used when moving the focus from window to window via keyboard traversal (e.g., Tab and Shift-Tab). Before setting the focus to a window, the traversal scripts first check whether the window is viewable (it and all its ancestors are mapped); if not, the window is skipped. A value of 0 means that this window should be skipped entirely during keyboard traversal. 1 means that the this window should always receive the input focus. |
| 32 | **text** => StringSpecifies a string to be displayed inside the widget. The way in which the string is displayed depends on the particular widget and may be determined by other options, such as **anchor** or **justify**. |
| 33 | **textvariable** => VariableSpecifies the name of a variable. The value of the variable is a text string to be displayed inside the widget; if the variable value changes then the widget will automatically update itself to reflect the new value. The way in which the string is displayed in the widget depends on the particular widget and may be determined by other options, such as **anchor** or **justify**. |
| 34 | **tile** => ImageSpecifies image used to display the widget. If image is the empty string, then the normal background color is displayed. |
| 35 | **troughcolor** => StringSpecifies the color to use for the rectangular trough areas in widgets such as scrollbars and scales. |
| 36 | **troughtile** => ImageSpecifies image used to display in the rectangular trough areas in widgets such as scrollbars and scales. |
| 37 | **underline** => IntegerSpecifies the integer index of a character to underline in the widget. This option is used by the default bindings to implement keyboard traversal for menu buttons and menu entries. 0 corresponds to the first character of the text displayed in the widget, 1 to the next character, and so on. |
| 38 | **wraplength** => IntegerFor widgets that can perform word-wrapping, this option specifies the maximum line length. |
| 39 | **xscrollcommand** => functionSpecifies a callback used to communicate with horizontal scrollbars. |
| 40 | **yscrollcommand** => functionSpecifies a callback used to communicate with vertical scrollbars. |**  **## Ruby/Tk 几何管理

几何管理负责根据要求定位不同的小部件。Tk 中的几何管理依赖于主部件和从部件的概念。

主控件是一个小部件，通常是顶级窗口或框架，其中将包含其他小部件，这些小部件称为从属部件。您可以将几何管理器视为控制主小部件，并决定其中显示的内容。

几何管理器将询问每个从属部件的自然尺寸，或者理想情况下希望显示的尺寸。然后，当它要求几何管理器管理该特定从属小部件时，它会获取该信息并将其与程序提供的任何参数相结合。

三个几何管理器*place、grid*和*pack*负责控制界面中每个小部件的大小和位置。

*   [网格](/ruby/ruby_tk_grid.htm)几何管理器，用于在网格中排列小部件。

*   [包](/ruby/ruby_tk_pack.htm)几何管理器，包绕型腔边缘。

*   [放置](/ruby/ruby_tk_place.htm)几何管理器用于固定或橡胶板放置。

## Ruby/Tk 事件处理

Ruby/Tk 支持*事件循环*，它从操作系统接收事件。这些操作包括按下按钮、击键、移动鼠标​​、调整窗口大小等。

Ruby/Tk 负责为您管理此事件循环。它将找出该事件适用于哪个小部件（用户是否单击了此按钮？如果按下了某个键，哪个文本框获得了焦点？），并相应地调度它。各个小部件知道如何响应事件，因此例如，当鼠标移到按钮上时，按钮可能会改变颜色，并在鼠标离开时恢复原状。

在更高级别上，Ruby/Tk 调用程序中的回调来指示小部件发生了重大事件。无论哪种情况，您都可以提供代码块或*Ruby Proc*对象来指定应用程序如何响应事件或回调。

让我们看一下如何使用bind 方法将基本窗口系统事件与处理这些事件的Ruby 过程关联起来。Bind 最简单的形式将指示事件名称的字符串和 Tk 用于处理事件的代码块作为其输入。

例如，要捕获某个小部件上第一个鼠标按钮的*ButtonRelease事件，您可以编写 -*

```
someWidget.bind('ButtonRelease-1') {
   ....code block to handle this event...
}

```

事件名称可以包含其他修饰符和详细信息。修饰符是一个类似于*Shift*、*Control*或*Alt 的*字符串，表示按下了其中一个修饰键。

例如，捕获用户按住*Ctrl*键并单击鼠标右键时生成的事件。

```
someWidget.bind('Control-ButtonPress-3', proc { puts "Ouch!" })

```

许多 Ruby/Tk 小部件可以在用户激活它们时*触发回调，并且您可以使用**命令*回调来指定在发生这种情况时调用特定的代码块或过程。如前所述，您可以在创建小部件时指定命令回调过程 -

```
helpButton = TkButton.new(buttonFrame) {
   text "Help"
   command proc { showHelp }
}

```

或者您可以稍后使用小部件的*命令*方法来分配它 -

```
helpButton.command proc { showHelp }

```

由于命令方法接受过程或代码块，因此您还可以将前面的代码示例编写为 -

```
helpButton = TkButton.new(buttonFrame) {
   text "Help"
   command { showHelp }
}

```

 **| Sr.No. | Tag & Event Description |
| 1 | **"1" (one)**Clicked left mouse button. |
| 2 | **"ButtonPress-1"**Clicked left mouse button. |
| 3 | **"Enter"**Moved mouse inside. |
| 4 | **"Leave"**Moved mouse outside. |
| 5 | **"Double-1"**Double clicked. |
| 6 | **"B3-Motion"**Right button drag from one position to another. |
| 7 | **Control-ButtonPress-3**Right button is pressed along with *Ctrl* Key. |
| 8 | **Alt-ButtonPress-1**Let button is pressed along with *Alt* Key. |**  **## 配置方法

配置方法可用于设置和检索任何小部件配置值*。*例如，要更改按钮的宽度，您可以随时调用配置方法，如下所示 -

```
require "tk"

button = TkButton.new {
   text 'Hello World!'
   pack
}
button.configure('activebackground', 'blue')
Tk.mainloop

```

要获取当前小部件的值，只需提供不带值的值，如下所示 -

```
color = button.configure('activebackground')

```

您还可以在不带任何选项的情况下调用configure，这将为您提供所有选项及其值的列表。

## cget方法

为了简单地检索选项的值，configure 返回的信息比您通常想要的更多。cget 方法仅返回当前值。

```
color = button.cget('activebackground')

```****