# JupyterLab - 安装和入门

---

安装前您可以在线试用 JupyterLab 的功能。访问[https://jupyter.org/try](https://jupyter.org/try)并选择“尝试 JupyterLab”选项。

![Jupyter实验室](img/c21e6b20d2ecc86edf685b5ab4360951.png)

启动器选项卡显示当前可用的内核和控制台。您可以基于其中任何一个启动一个新的基于笔记本/终端。左栏还有文件浏览器、运行内核、选项卡和设置视图的选项卡。

JupyterLab 通常随 Anaconda 发行版自动安装。但是，也可以使用以下 `conda` 命令单独安装 -

```
conda install -c conda-forge jupyterlab
```

您还可以使用 `pip3` 命令来实现此目的 -

```
pip3 install jupyterlab
```

要启动 JupyterLab 应用程序，最方便的方法是从 `Anaconda Navigator`（如果已安装）启动。

![蟒蛇导航器](img/6fcde7979aaaccc73df29c5fa7ee431e.png)

或者使用以下命令从 Windows/Linux 命令终端或 Anaconda 提示符的命令行启动它 -

```
jupyter lab
```

无论哪种方式，JupyterLab 应用程序的启动屏幕如下所示 -

![JupyterLab 启动屏幕](img/aff1f3e0756a183a8cab5b783103f375.png)