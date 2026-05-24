# Chart.js - 圆环图

* * *

Chart.js 圆环图是最常用的表示数据集的图表之一。圆环图分为多个部分，每个部分的弧线显示每条数据的比例值。如果你想展示数据之间的关系比例，圆环图是一个很好的选择。

以下是圆环图中用于数据集属性的命名空间 -

*   **data.datasets[index]** - 它仅提供此数据集的选项。

*   **options.datasets.doughnut** - 它为所有甜甜圈数据集提供选项。

*   **options.elements.arc** - 它为所有弧元素提供选项。

*   **选项**- 它提供整个图表的选项

我们需要使用 type: 'doughnut' 来创建圆环图。

## 例子

让我们举一个例子，借助它我们将创建一个圆环图 -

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
         type: 'doughnut',
         data: {
            labels: ["HTML", "CSS", "JAVASCRIPT", "CHART.JS", "JQUERY", "BOOTSTRP"],
            datasets: [{
            label: "online tutorial subjects",
            data: [20, 40, 13, 35, 20, 38],
            backgroundColor: ['yellow', 'aqua', 'pink', 'lightgreen', 'gold', 'lightblue'],
            hoverOffset: 5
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

![圆环图](img/1449713a47349e961573f3b3a3f9e388.png)