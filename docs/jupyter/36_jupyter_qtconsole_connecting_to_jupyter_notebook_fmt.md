# 连接到 Jupyter 笔记本

* * *

有一个`%qtconsole`魔术命令可用于 Jupyter Notebook。这将调用`QtConsole`作为笔记本前端的从属终端。这样，笔记本和`Qtconsole`终端之间的数据就可以共享了。

![连接 Jupyter 笔记本](img/779a60f63373dd60e00a342a10608a56.png)

您可以看到笔记本中的变量可以在`qtconsole`窗口中访问。此外，`Qtconsole`中的一个新变量也被用回笔记本中。

观察输入和输出单元在两者之间递增编号。