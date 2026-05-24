# Chart.js - 极地面积图

* * *

Chart.js 极地面积图类似于饼图。唯一的区别是，在极面积图中，每个线段具有相同的角度，即线段的半径根据值而不同。如果您想显示数据之间的比较，但也想显示上下文的值范围，极坐标面积图是一个很好的选择。

以下是极地面积图中用于数据集属性的命名空间 -

*   **data.datasets[index]** - 它仅提供此数据集的选项。

*   **options.datasets.polarArea** - 它提供所有 PolarArea 数据集的选项。

*   **options.elements.arc** - 它为所有弧元素提供选项。

*   **选项**- 它提供整个图表的选项

我们需要使用**type: "polar"**来创建极地面积图。

## 例子

让我们举一个例子，我们将在其帮助下创建极地面积图 -

```
<!DOCTYPE>
<html>
<head>
   <meta charset- "UTF-8" />
   <meta name="viewport" content="width=device-width, initial-scale=1" />
   <title>chart.js</title>
</head>
<body>
   <canvas id="chartId" aria-label="chart" height="350" width="580"></canvas>
   <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.1.1/chart.min.js"></script>
   <script>
      var chrt = document.getElementById("chartId").getContext("2d");
      var chartId = new Chart(chrt, {
         type: 'polarArea',
         data: {
            labels: ["HTML", "CSS", "JAVASCRIPT", "CHART.JS", "JQUERY", "BOOTSTRP"],
            datasets: [{
               label: "online tutorial subjects",
               data: [20, 40, 15, 35, 25, 38],
               backgroundColor: ['yellow', 'aqua', 'pink', 'lightgreen', 'gold', 'lightblue'],
            }],
         },
         options: {
            responsive: false,
         },
      });
   </script>
</body>
</html>

```

## 输出

![极地面积图](img/570f665bdc1caa83e77bcc24d2bee6c1.png)