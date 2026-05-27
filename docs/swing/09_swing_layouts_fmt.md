# SWING - 布局

---

布局是指容器内组件的排列。换句话说，布局可以说是将组件放置在容器内的特定位置。布局控件的任务由布局管理器自动完成。

## 布局管理器

布局管理器自动定位容器内的所有组件。即使您不使用布局管理器，组件仍然由默认布局管理器定位。可以手动布置控件，但是，由于以下两个原因，这变得非常困难。

* 在容器内处理大量的控件是非常繁琐的。
* 通常，当我们需要排列组件时，不会给出组件的宽度和高度信息。

Java 提供了各种布局管理器来定位控件。尺寸、形状和排列等属性因布局管理器而异。当小应用程序或应用程序窗口的大小改变时，组件的大小、形状和排列也相应地改变，即布局管理器适应小应用程序查看器或应用程序窗口的尺寸。

布局管理器与每个容器对象相关联。每个布局管理器都是实现 `LayoutManager` 接口的类的一个对象。

以下是定义布局管理器功能的接口。

| 编号 | 接口及说明 |
| :--- | :--- |
| 1 | [布局管理器](/swing/swing_layoutmanager.htm) `LayoutManager` 接口声明了类需要实现的方法，该类的对象将充当布局管理器。 |
| 2 | [布局管理器2](/swing/swing_layoutmanager2.htm) `LayoutManager2` 是 `LayoutManager` 的子接口。该接口适用于那些知道如何基于布局约束对象来布局容器的类。 |

## AWT 布局管理器类

以下是使用 AWT 设计 GUI 时常用的控件列表。

| 编号 | 布局管理器和描述 |
| :--- | :--- |
| 1 | [边框布局](/swing/swing_borderlayout.htm) `BorderLayout` 将组件排列为适合五个区域：东、西、北、南和中心。 |
| 2 | [卡片布局](/swing/swing_cardlayout.htm) `CardLayout` 对象将容器中的每个组件视为一张卡片。一次只能看到一张卡。 |
| 3 | [流式布局](/swing/swing_flowlayout.htm) `FlowLayout` 是默认布局。它将组件按定向流进行布局。 |
| 4 | [网格布局](/swing/swing_gridlayout.htm) `GridLayout` 以矩形网格的形式管理组件。 |
| 5 | [网格包布局](/swing/swing_gridbaglayout.htm) 这是最灵活的布局管理器类。`GridBagLayout` 的对象可以垂直、水平或沿基线对齐组件，而不需要相同大小的组件。 |
| 6 | [组布局](/swing/swing_grouplayout.htm) `GroupLayout` 对组件进行分层分组，以便将它们放置在容器中。 |
| 7 | [Spring布局](/swing/swing_springlayout.htm) `SpringLayout` 根据一组约束来定位其关联容器的子级。 |