# Chart.js - 雷达图

* * *

Chart.js 雷达图，顾名思义，用于显示多个数据点以及这些数据点之间的差异。借助雷达图，我们可以轻松比较两个或多个不同数据集的点。

以下是雷达图中用于数据集属性的命名空间 -

*   **data.datasets[index]** - 它仅提供此数据集的选项。

*   **options.datasets.line** - 它提供所有线数据集的选项。

*   **options.elements.line** - 它提供所有行元素的选项。

*   **options.elements.point** - 它为所有点元素提供选项。

*   **选项**- 它提供整个图表的选项

我们需要使用**type:“radar”**来创建雷达图。

## 例子

让我们举一个例子，借助它我们将创建一个雷达图 -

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
         type: 'radar',
         data: {
            labels: ["HTML", "CSS", "JAVASCRIPT", "CHART.JS", "JQUERY", "BOOTSTRP"],
            datasets: [{
               label: "online tutorial subjects",
               data: [20, 40, 33, 35, 30, 38],
               backgroundColor: ['lightgrey'],
               pointBackgroundColor: ['yellow', 'aqua', 'pink', 'lightgreen', 'lightblue', 'gold'],
               borderColor: ['black'],
               borderWidth: 1,
               pointRadius: 6,
            }],
         },
         options: {
            responsive: false,
            elements: {
               line: {
                  borderWidth: 3
               }
            }
         },
      });
   </script>
</body>
</html>

```

## 输出

![Chart.js 雷达图](img/9e79fa7fdd08c6b5c75609677c380c15.png)