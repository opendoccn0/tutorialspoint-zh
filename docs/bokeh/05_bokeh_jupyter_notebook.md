# Bokeh - Jupyter Notebook

* * *

在 Jupyter Notebook 中显示 Bokeh 图与上面的非常相似。您需要做的唯一更改是从 bokeh.plotting 模块导入output_notebook 而不是output_file。

```
from bokeh.plotting import figure, output_notebook, show

```

调用output_notebook()函数将Jupyter笔记本的输出单元设置为show()函数的目标，如下所示 -

```
output_notebook()
show(p)

```

在笔记本单元格中输入代码并运行它。正弦波将显示在笔记本内部。