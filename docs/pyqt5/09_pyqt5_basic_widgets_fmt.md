# PyQt5 - 基本小部件

---

这是我们将在本章中一一讨论的小部件列表。

| 先生编号 | 小部件和描述 |
| :--- | :--- |
| 1 | [`QLabel`](/pyqt5/pyqt5_qlabel_widget.htm) 对象充当占位符来显示不可编辑的文本或图像，或者动画 GIF 的电影。它还可以用作其他小部件的助记键。 |
| 2 | [`QLineEdit`](/pyqt5/pyqt5_qlineedit_widget.htm) 对象是最常用的输入字段。它提供了一个可以在其中输入一行文本的框。为了输入多行文本，需要 `QTextEdit` 对象。 |
| 3 | [`QPushButton`](/pyqt5/pyqt5_qpushbutton_widget.htm) 类对象呈现一个按钮，单击该按钮时可以对其进行编程以调用特定功能。 |
| 4 | [`QRadioButton`](/pyqt5/pyqt5_qradiobutton_widget.htm) 类对象提供带有文本标签的可选按钮。用户可以选择表单上呈现的众多选项之一。该类派生自 `QAbstractButton` 类。 |
| 5 | [`QCheckBox`](/pyqt5/pyqt5_qcheckbox_widget.htm) 对象添加到父窗口时，文本标签之前会出现一个矩形框。就像 `QRadioButton` 一样，它也是一个可选择的按钮。 |
| 6 | [`QComboBox`](/pyqt5/pyqt5_qcombobox_widget.htm) 对象呈现一个可供选择的项目的下拉列表。仅显示当前选定的项目所需的表单上所需的最小屏幕空间。 |
| 7 | [`QSpinBox`](/pyqt5/pyqt5_qspinbox_widget.htm) 对象向用户呈现一个文本框，该文本框显示一个整数，右侧带有向上/向下按钮。 |
| 8 | [`QSlider` 小部件和信号](/pyqt5/pyqt5_qslider_widget_signal.htm) 类对象向用户提供了一个可以在其上移动手柄的凹槽。它是一个控制有界值的经典小部件。 |
| 9 | [`QMenuBar`、`QMenu` 和 `QAction`](/pyqt5/pyqt5_qmenubar_qmenu_qaction_widgets.htm) 对象标题栏正下方的水平 `QMenuBar` 保留用于显示 `QMenu` 对象。 |
| 10 | [`QToolBar`](/pyqt5/pyqt5_qtoolbar_widget.htm) 小部件是一个可移动面板，由文本按钮、带有图标的按钮或其他小部件组成。 |
| 11 | [`QInputDialog`](/pyqt5/pyqt5_qinputdialog_widget.htm) 这是一个预配置的对话框，带有一个文本字段和两个按钮：“确定”和“取消”。用户单击“确定”按钮或按 Enter 键后，父窗口会收集文本框中的输入。 |
| 12 | [`QFontDialog`](/pyqt5/pyqt5_qfontdialog_widget.htm) 另一个常用的对话框，字体选择器小部件是 `QDialog` 类的视觉外观。该对话框的结果是一个 `QFont` 对象，可以由父窗口使用。 |
| 13 | [`QFileDialog`](/pyqt5/pyqt5_qfiledialog_widget.htm) 该小部件是一个文件选择器对话框。它使用户能够浏览文件系统并选择要打开或保存的文件。该对话框可以通过静态函数或通过调用对话框对象上的 `exec_()` 函数来调用。 |
| 14 | [`QTabWidget`](/pyqt5/pyqt5_qtabwidget.htm) 如果表单有太多字段无法同时显示，则可以将它们排列在位于选项卡式小部件的每个选项卡下的不同页面中。`QTabWidget` 提供了一个选项卡栏和一个页面区域。 |
| 15 | [`QStackedWidget`](/pyqt5/pyqt5_qstackedwidget.htm) 的功能与 `QTabWidget` 类似。它还有助于有效地使用窗口的客户区。 |
| 16 | [`QSplitter`](/pyqt5/pyqt5_qsplitter_widget.htm) 这是另一个高级布局管理器，它允许通过拖动子部件之间的边界来动态更改子部件的大小。Splitter 控件提供了一个手柄，可以拖动该手柄来调整控件的大小。 |
| 17 | [`QDockWidget`](/pyqt5/pyqt5_qdockwidget.htm) 可停靠窗口是可以保持浮动状态或可以附加到主窗口指定位置的子窗口。`QMainWindow` 类的主窗口对象有一个为可停靠窗口保留的区域。 |
| 18 | [`QStatusBar`](/pyqt5/pyqt5_qstatusbar_widget.htm) 对象在底部保留一个水平条作为状态栏。它用于显示永久或上下文状态信息。 |
| 19 | [`QListWidget`](/pyqt5/pyqt5_qlistwidget.htm) 类是一个基于项目的接口，用于从列表中添加或删除项目。列表中的每个项目都是一个 `QListWidgetItem` 对象。`ListWidget` 可以设置为多选。 |
| 20 | [`QScrollBar`](/pyqt5/pyqt5_qscrollbar_widget.htm) 滚动条控件使用户能够访问文档中可视区域之外的部分。它提供当前位置的视觉指示器。 |
| 21 | [`QCalendarWidget`](/pyqt5/pyqt5_qcalender_widget.htm) 是一个有用的日期选择器控件。它提供了基于月份的视图。用户可以通过使用鼠标或键盘来选择日期，默认为今天的日期。 |