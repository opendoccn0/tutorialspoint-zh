# Jupyter Notebook - 绘图

Jupyter Notebook 的 IPython 内核能够在输入单元格中显示代码图。它与`matplotlib`库无缝协作。即使未调用绘图对象的`show()`函数，带有`%matplotlib`魔术函数的内联选项也会渲染绘图单元格。`show()`函数使图形显示在单元格下方，而没有带有数字的`out[]`。

![Matplotlib 库](img/430d2840a36bd3508f08c72394051469.png)

现在，在末尾添加`plt.show()`并再次运行单元格以查看差异。

请注意，`%matplotlib notebook`魔术渲染交互式绘图。

在图的正下方，您可以找到一个工具栏，用于切换视图、平移、缩放和下载选项。

![Matplotlib 库工具栏](img/ab068c6f722437cf94cbb2ef1a10a156.png)

重要的是，如果您修改图下方的数据，显示会动态更改，而无需绘制另一个图。

在上面的例子中，改变下面单元格中`x`和`y`的数据集并重新绘制图形，上面的图形就会动态刷新。

![修改下面的数据](img/6c4e808aa4e78917e6024be6ca518c36.png)