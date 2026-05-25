# AWT 菜单类

我们知道，每个顶级窗口都有一个与之关联的菜单栏。该菜单栏包含最终用户可用的各种菜单选项。此外，每个选项都包含称为下拉菜单的选项列表。`Menu`和`MenuItem`控件是`MenuComponent`类的子类。

## 菜单层次结构

![AWT 菜单层次结构](img/c52ca4f8f1520beecafd4150c3559a0a.png)

## 菜单控制

| 先生。没有。 | 控制与描述 |
| --- | --- |
| 1 | [`菜单组件`](/awt/awt_menu_component.htm)它是所有菜单相关控件的顶级类。 |
| 2 | [`菜单栏`](/awt/awt_menubar_control.htm)`MenuBar`对象与顶级窗口相关联。 |
| 3 | [`菜单项`](/awt/awt_menuitem_control.htm)菜单中的项目必须属于`MenuItem`或其任何子类。 |
| 4 | [`菜单`](/awt/awt_menu_control.htm)`Menu`对象是一个从菜单栏显示的下拉菜单组件。 |
| 5 | [`复选框菜单项`](/awt/awt_checkboxmenuitem_control.htm)`CheckboxMenuItem`是`MenuItem`的子类。 |
| 6 | [`弹出菜单`](/awt/awt_popupmenu_control.htm)`PopupMenu`可以在组件内的指定位置动态弹出。 |