# Bokeh - 绘图工具

渲染Bokeh图时，通常会在图的右侧出现一个工具栏。它包含一组默认工具。首先，工具栏的位置可以通过`figure()`函数中的`toolbar_location`属性来配置。该属性可以采用以下值之一：

*   `"above"`
*   `"below"`
*   `"left"`
*   `"right"`
*   `"none"`

例如，以下语句将导致工具栏显示在图下方：

```python
Fig = figure(toolbar_location = "below")
```

该工具栏可以根据需要通过添加`bokeh.models`模块中定义的各种工具所需的内容来配置。例如：

```python
Fig.add_tools(WheelZoomTool())
```

这些工具可分为以下类别：

*   平移/拖动工具
*   单击/点击工具
*   滚动/捏合工具

| 工具 | 描述 | 图标 |
| :--- | :--- | :--- |
| 框选工具<br>名称：`'box_select'` | 允许用户通过左键拖动鼠标来定义矩形选择区域 | ![框选工具](img/d74c997e9d18330b732ebfc1414f16af.png) |
| 套索选择工具<br>名称：`'lasso_select'` | 允许用户通过鼠标左键拖动来定义任意区域进行选择 | ![套索选择工具](img/3b16c79a44070a48542619683179abf4.png) |
| 平移工具<br>名称：`'pan'`，`'xpan'`，`'ypan'` | 允许用户通过左键拖动鼠标来平移绘图 | ![平移工具](img/ce6da4a1b99b1d81587aabf5cee309b6.png) |
| 点击工具<br>名称：`'tap'` | 允许用户通过单击鼠标左键来选择单个点 | ![点击工具](img/db5339e9513d056e8fe9c7c7966f5e03.png) |
| 滚轮缩放工具<br>名称：`'wheel_zoom'`、`'xwheel_zoom'`、`'ywheel_zoom'` | 以当前鼠标位置为中心放大和缩小绘图。 | ![滚轮缩放工具](img/092e52219204ce892fda7000fb07d966.png) |
| 轮盘工具<br>名称：`'xwheel_pan'`、`'ywheel_pan'` | 沿指定尺寸平移绘图窗口，而不更改窗口的纵横比。 | ![轮盘工具](img/c6c8e1d4abbd86a03ba83bb775f7fea5.png) |
| 重置工具<br>名称：`'reset'` | 将绘图范围恢复为其原始值。 | ![重置工具](img/13770bcbf3d12af69af28a7588e5cd3b.png) |
| 保存工具<br>名称：`'save'` | 允许用户保存绘图的 PNG 图像。 | ![保存工具](img/a440d52c7fb6ea3dad86e1176ed1b3c9.png) |
| 放大工具<br>名称：`'zoom_in'`、`'xzoom_in'`、`'yzoom_in'` | 放大工具将增加绘图在 x、y 或两个坐标上的缩放 | ![放大工具](img/e0045c9892311c88b2006b331bec6638.png) |
| 缩小工具<br>名称：`'zoom_out'`、`'xzoom_out'`、`'yzoom_out'` | 缩小工具将减小 x、y 或两个坐标中绘图的缩放 | ![缩小工具](img/a9c6827cc2fd6b22b830e814ffb36bec.png) |
| 十字准线工具<br>名称：`'crosshair'` | 在绘图上以当前鼠标位置为中心绘制十字准线注释。 | ![十字准线工具](img/0f188dc7c7d2a2e572abf06b89c2927d.png) |