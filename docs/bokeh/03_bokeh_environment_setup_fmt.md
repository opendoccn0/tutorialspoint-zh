# Bokeh - 环境设置

Bokeh 只能安装在`CPython`版本`2.7`和`3.5+`上，无论是标准发行版还是 Anaconda 发行版。在撰写本教程时，Bokeh 的当前版本是`ver. 1.3.4`。Bokeh 包具有以下依赖项：

*   `Jinja2` >= 2.7
*   `numpy` >= 1.7.1
*   `packaging` >= 16.8
*   `Pillow` >= 4.0
*   `python-dateutil` >= 2.1
*   `pyyaml` >= 3.10
*   `six` >= 1.5.2
*   `tornado` >= 4.3

一般来说，使用 Python 内置的包管理器`pip`安装 Bokeh 时会自动安装上述包，如下所示：

```
pip3 install bokeh
```

如果您使用 Anaconda 发行版，请使用`conda`包管理器，如下所示：

```
conda install bokeh
```

除了上述依赖项之外，出于特定目的，您可能还需要其他软件包，例如`pandas`、`psutil`等。

要验证 Bokeh 是否已成功安装，请在 Python 终端中导入`bokeh`包并检查其版本：

```
>>> import bokeh
>>> bokeh.__version__
'1.3.4'
```