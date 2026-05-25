# Bokeh - 扩展Bokeh

---

`Bokeh` 与各种其他库很好地集成，允许您为每项任务使用最合适的工具。`Bokeh` 生成 `JavaScript`，这一事实使得将 `Bokeh` 输出与各种 `JavaScript` 库（例如 `PhosphorJS`）相结合成为可能。

`Datashader` [(https://github.com/bokeh/datashader)](https://github.com/bokeh/datashader)是另一个可以扩展 `Bokeh` 输出的库。它是一个 `Python` 库，可将大型数据集预渲染为大型光栅图像。这种能力克服了浏览器在处理非常大的数据时的限制。`Datashader` 包含用于构建交互式 `Bokeh` 绘图的工具，这些工具可以在 `Bokeh` 中缩放和平移时动态重新渲染这些图像，从而可以在 `Web` 浏览器中处理任意大的数据集。

另一个库是 `Holoviews`（[http://holoviews.org/）](http://holoviews.org/)，它为构建 `Bokeh` 图提供了一个简洁的声明式界面，特别是在 `Jupyter Notebook` 中。它有助于快速构建用于数据分析的图形原型。