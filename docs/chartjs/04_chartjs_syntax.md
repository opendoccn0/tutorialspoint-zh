# Chart.js - 语法

* * *

要使用 Chart.js 库创建图表，我们需要了解有关图表的以下详细信息 -

*   图表的位置
*   图表类型
*   图表配置
*   反应能力

让我们以一个简单的 Chart.js 为例，了解如何在代码中提供这些数据 -

## 例子

在此示例中，我们将使用 Chart.js 库创建一个基本图表 -

```
<!DOCTYPE>
<html>
<head>
   <meta charset- "UTF-8" />
   <meta name="viewport" content="width=device-width, initial-scale=1" />
   <title>chart.js</title>
</head>
<body>
   <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.1.1/chart.min.js"></script>
   <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.1.1/helpers.esm.min.js"></script>
   <canvas id="graph" aria - label="chart" height="350" width="580"></canvas>
   <script>
      var chrt = document.getElementById("graph");
      var graph = new Chart(chrt, {
         type: 'bar',
         data: {
            labels: ["HTML", "CSS", "JAVASCRIPT", "CHART.JS", "JQUERY", "BOOTSTRP"],
            datasets: [{
               label: "online tutorial subjects",
               data: [9, 8, 10, 7, 6, 12],
            }],
         },
         options: {
            responsive: true,
         },
      });
   </script>
</body>
</html>

```

使用“编辑并运行”选项并运行此代码以查看其生成的图表类型。

## 描述

下面给出的是 Chart.js 语法中使用的各种对象的描述 -

*   **Canvas** - 它帮助我们选择图形或图表的位置。您可以提供图表的高度和宽度。

*   **图表**- 顾名思义，该对象将使用画布 id 创建图表或图形。

*   **类型**- 提供多种类型的图表和图表，如饼图、条形图、气泡图等。您可以根据需要选择图表类型。

*   **标签**- 标签将标题分配给图形或图表的不同元素。例如，HTML、CSS、JAVASCRIPT 等是上面给出的示例中的标签。

*   **标签**- 与标签类似，对象标签将标题分配给图形或图表本身。

*   **数据**- 数据对象提供图形元素的值。例如，9、8、10、7、12等是在上面给出的示例中分配给各种标签的数据。

*   **选项**- 选项对象添加的是动画、集成、响应我们的图形或图表等功能。