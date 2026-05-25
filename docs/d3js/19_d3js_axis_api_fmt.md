# D3.js - 轴 API

D3提供了绘制坐标轴的函数。轴由线条、刻度和标签组成。轴使用比例，因此每个轴都需要指定一个比例才能使用。

## 配置轴 API

您可以使用以下脚本配置 API。

```html
<script src = "https://d3js.org/d3-axis.v1.min.js"></script>
<script>

</script>
```

## 轴 API 方法

D3 提供了以下重要的绘制轴的函数。它们简要描述如下。

*   `d3.axisTop()` - 此方法用于创建顶部水平轴。
*   `d3.axisRight()` - 此方法用于创建垂直的右轴。
*   `d3.axisBottom()` - 此方法用于创建底部水平轴。
*   `d3.axisLeft()` - 创建左垂直轴。

### 工作示例

让我们学习如何将 x 轴和 y 轴添加到图表中。为此，我们需要遵守以下步骤。

**步骤 1** - 定义变量 - 使用以下代码定义 SVG 和数据变量。

```javascript
var width = 400, height = 400;
var data = [100, 150, 200, 250, 280, 300];
var svg = d3.select("body")
   .append("svg")
   .attr("width", width)
   .attr("height", height);
```

**步骤 2** - 创建尺度线性函数 - 为 x 和 y 轴创建尺度线性函数，如下定义。

```javascript
var xscale = d3.scaleLinear()
   .domain([0, d3.max(data)])
   .range([0, width - 100]);

var yscale = d3.scaleLinear()
   .domain([0, d3.max(data)])
   .range([height/2, 0]);
```

在这里，我们创建了一个线性标度并指定了域和范围。

**步骤 3** - 将比例添加到 x 轴 - 现在，我们可以使用以下代码将比例添加到 x 轴。

```javascript
var x_axis = d3.axisBottom()
   .scale(xscale);
```

在这里，我们使用 `d3.axisBottom` 创建 x 轴并为其提供之前定义的比例。

**步骤 4** - 向 y 轴添加刻度 - 使用以下代码向 y 轴添加刻度。

```javascript
var y_axis = d3.axisLeft()
   .scale(yscale);
```

在这里，我们使用 `d3.axisLeft` 创建 y 轴并为其提供上面定义的比例。

**步骤 5** - 应用转换 - 您可以附加组元素并插入 x、y 轴，其定义如下。

```javascript
svg.append("g")
   .attr("transform", "translate(50, 10)")
   .call(y_axis);
```

**步骤 6** - 附加组元素 - 使用以下代码应用过渡和组元素。

```javascript
var xAxisTranslate = height/2 + 10;
svg.append("g")
   .attr("transform", "translate(50, " + xAxisTranslate  +")")
   .call(x_axis)
```

**步骤 7** - 工作示例 - 以下代码块给出了完整的代码列表。创建网页 `axes.html` 并向其添加以下更改。

[现场演示](http://tpcg.io/KVT6Im)

```html
<html>
   <head>
      <script type = "text/javascript" src = "https://d3js.org/d3.v4.min.js"></script>
      <style>
         svg text {
            fill: purple;
            font: 12px sans-serif;
            text-anchor: end;
         }
      </style>
   </head>

<body>
      <script>
         var width = 400, height = 400;
         var data = [100, 120, 140, 160, 180, 200];
         var svg = d3.select("body")
            .append("svg")
            .attr("width", width)
            .attr("height", height);

         var xscale = d3.scaleLinear()
            .domain([0, d3.max(data)])
            .range([0, width - 100]);

         var yscale = d3.scaleLinear()
            .domain([0, d3.max(data)])
            .range([height/2, 0]);

         var x_axis = d3.axisBottom().scale(xscale);

         var y_axis = d3.axisLeft().scale(yscale);

         svg.append("g")
            .attr("transform", "translate(50, 10)")
            .call(y_axis);

         var xAxisTranslate = height/2 + 10;

         svg.append("g")
            .attr("transform", "translate(50, " + xAxisTranslate  +")")
            .call(x_axis)
      </script>
   </body>
</html>
```

现在，请求浏览器，我们将看到以下变化。

[/d3js/src/axes.htm](/d3js/src/axes.htm)