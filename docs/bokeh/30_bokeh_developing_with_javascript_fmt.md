# Bokeh - 使用 JavaScript 进行开发

Bokeh Python 库以及 R、Scala 和 Julia 等其他语言的库主要与 BokehJS 进行高层交互。Python 程序员不必担心 JavaScript 或 Web 开发。但是，可以使用 BokehJS API，直接使用 BokehJS 进行纯 JavaScript 开发。

BokehJS 对象（例如字形和小部件）的构建或多或少与 Bokeh Python API 类似。通常，任何 Python 类都可以作为 JavaScript 中的 `Bokeh.ClassName` 使用。例如，Python 中获取的 `Range1d` 对象。

```python
xrange = Range1d(start=-0.5, end=20.5)
```

它相当于用 BokehJS 获得：

```javascript
var xrange = new Bokeh.Range1d({ start: -0.5, end: 20.5 });
```

当嵌入 HTML 文件中时，遵循 JavaScript 代码会在浏览器中呈现简单的线图。

首先将所有 BokehJS 库包含在网页的 `<head>..</head>` 部分中，如下所示：

```html
<head>
<script type="text/javascript" src="https://cdn.pydata.org/bokeh/release/bokeh-1.3.4.min.js"></script>
<script type="text/javascript" src="https://cdn.pydata.org/bokeh/release/bokeh-widgets-1.3.4.min.js"></script>
<script type="text/javascript" src="https://cdn.pydata.org/bokeh/release/bokeh-tables-1.3.4.min.js"></script>
<script type="text/javascript" src="https://cdn.pydata.org/bokeh/release/bokeh-gl-1.3.4.min.js"></script>
<script type="text/javascript" src="https://cdn.pydata.org/bokeh/release/bokeh-api-1.3.4.min.js"></script>
<script type="text/javascript" src="https://cdn.pydata.org/bokeh/release/bokeh-api-1.3.4.min.js"></script>
</head>
```

在主体部分中，以下 JavaScript 片段构建了 Bokeh 图的各个部分。

```javascript
<script>
// create some data and a ColumnDataSource
var x = Bokeh.LinAlg.linspace(-0.5, 20.5, 10);
var y = x.map(function (v) { return v * 0.5 + 3.0; });
var source = new Bokeh.ColumnDataSource({ data: { x: x, y: y } });
// make the plot
var plot = new Bokeh.Plot({
   title: "BokehJS Plot",
   plot_width: 400,
   plot_height: 400
});

// add axes to the plot
var xaxis = new Bokeh.LinearAxis({ axis_line_color: null });
var yaxis = new Bokeh.LinearAxis({ axis_line_color: null });
plot.add_layout(xaxis, "below");
plot.add_layout(yaxis, "left");

// add a Line glyph
var line = new Bokeh.Line({
   x: { field: "x" },
   y: { field: "y" },
   line_color: "#666699",
   line_width: 2
});
plot.add_glyph(line, source);

Bokeh.Plotting.show(plot);
</script>
```

将以上代码保存为网页并在您选择的浏览器中打开它。

![BokehJS 库](img/04a242dd7166d1720602b96a5827cc95.png)