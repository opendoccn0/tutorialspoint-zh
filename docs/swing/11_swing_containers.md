# SWING - 容器

* * *

容器是 SWING GUI 组件的一个组成部分。容器提供了可以放置组件的空间。AWT 中的容器本身就是一个组件，并且它提供向自身添加组件的功能。以下是需要考虑的一些值得注意的要点。

*   Container的子类称为Container。例如，JPanel、JFrame 和 JWindow。

*   容器只能向其自身添加一个组件。

*   每个容器中都存在默认布局，可以使用**setLayout**方法覆盖它。

## 摇摆容器

以下是使用 SWING 设计 GUI 时常用的容器列表。

| 先生。 | 容器及描述 |
| 1 | [控制板](/swing/swing_jpanel.htm)JPanel 是最简单的容器。它提供了可以放置任何其他组件（包括其他面板）的空间。 |
| 2 | [框架](/swing/swing_jframe.htm)JFrame 是一个带有标题和边框的顶级窗口。 |
| 3 | [窗户](/swing/swing_jwindow.htm)JWindow 对象是一个没有边框和菜单栏的顶级窗口。 |