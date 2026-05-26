# PyGTK - 窗口类

---

`gtk.Window`类的对象提供了一个用户通常认为是 Window 的小部件。该小部件是一个容器，因此它可以容纳一个子小部件。它提供了一个用标题栏和调整大小控件装饰的可显示区域。

`gtk.Window`类具有以下构造函数：

```python
gtk.Window(type)
```

`type`参数采用以下值之一：

| 常量 | 说明 |
| :--- | :--- |
| `gtk.WINDOW_TOPLEVEL`（默认） | 该窗口没有父窗口。顶层窗口是主应用程序窗口和对话框。 |
| `gtk.WINDOW_POPUP` | 这扇窗户没有框架或装饰。弹出窗口用于菜单和工具提示。 |

下面列出了`gtk.Window`类的一些重要方法：

| 序号 | 方法和说明 |
| :--- | :--- |
| 1 | `set_title(string)`：这会将`gtk.Window`的“title”属性设置为`string`指定的值。窗口的标题将显示在其标题栏中。 |
| 2 | `get_title()`：这将返回窗口的标题（如果设置）。 |
| 3 | `set_position()`：这设置了窗口的位置。预定义的位置常数是：<br>- `gtk.WIN_POS_NONE`<br>- `gtk.WIN_POS_CENTER`<br>- `gtk.WIN_POS_MOUSE`<br>- `gtk.WIN_POS_CENTER_ALWAYS`<br>- `gtk.WIN_POS_CENTER_ON_PARENT` |
| 4 | `set_focus()`：这将指定的小部件设置为窗口的焦点小部件。 |
| 5 | `set_resizable()`：默认情况下这是`true`。`set_resizable()`帮助用户设置窗口的大小。 |
| 6 | `set_decorated()`：默认情况下这是`true`。如果为`false`，则标题栏和窗口的大小调整控件将被禁用。 |
| 7 | `set_modal()`：如果为`true`，窗口将变为模态窗口并阻止与其他窗口的交互。这用于对话框小部件。 |
| 8 | `set_default_size()`：这会将窗口的默认大小设置为指定的宽度和高度（以像素为单位）。 |

`gtk.Window`小部件发出以下信号：

| 信号 | 说明 |
| :--- | :--- |
| `activate-default` | 当窗口的默认子窗口小部件通常由用户按 Return 或 Enter 键激活时，会发出此信号。 |
| `activate-focus` | 当用户通常按空格键激活具有焦点的子窗口小部件时，会发出此信号。 |
| `move-focus` | 当用户按下 Tab、Shift+Tab 或向上、向下、向左或向右箭头键时，窗口的子窗口小部件内的焦点发生更改时，会发出此信号。 |
| `set-focus` | 当焦点更改为`window`中的`widget`时，会发出此信号。 |