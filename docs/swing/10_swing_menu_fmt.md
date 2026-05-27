# SWING - 菜单类

* * *

我们知道，每个顶级窗口都有一个与之关联的菜单栏。该菜单栏包含最终用户可用的各种菜单选项。此外，每个选项都包含一个选项列表，称为下拉菜单。`Menu` 和 `MenuItem` 控件是 `MenuComponent` 类的子类。

## 菜单层次结构

![Swing 菜单层次结构](img/a8a4cdf753546bc94f4a2d07798215f7.png)

## 菜单控制

| 先生。 | 类别和描述 |
| 1 | [`JMenuBar`](/swing/swing_jmenubar_control.htm)`JMenuBar` 对象与顶级窗口关联。 |
| 2 | [`JMenuItem`](/swing/swing_jmenuitem_control.htm)菜单中的项目必须属于 `JMenuItem` 或其任何子类。 |
| 3 | [`JMenu`](/swing/swing_jmenu_control.htm)`JMenu` 对象是一个从菜单栏显示的下拉菜单组件。 |
| 4 | [`JCheckboxMenuItem`](/swing/swing_jcheckboxmenuitem_control.htm)`JCheckboxMenuItem` 是 `JMenuItem` 的子类。 |
| 5 | [`JRadioButtonMenuItem`](/swing/swing_jradiobuttonmenuitem_control.htm)`JRadioButtonMenuItem` 是 `JMenuItem` 的子类。 |
| 6 | [`JPopupMenu`](/swing/swing_jpopupmenu_control.htm)`JPopupMenu` 可以在组件内的指定位置动态弹出。 |