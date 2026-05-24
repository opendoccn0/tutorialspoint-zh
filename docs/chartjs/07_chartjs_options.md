# Chart.js - 选项

* * *

在 Chart.js 中，使用上下文相关的路由，选项从代码顶部解析到代码底部。我们有不同级别的选项，如下所示 -

## 图表级别选项

我们有三个图表级别选项 -

*   选项
*   覆盖
*   默认值

## 数据集级别选项

Chart.js 为我们提供了以下在数据集级别使用的选项 -

*   数据集
*   选项.数据集
*   选项
*   覆盖
*   默认数据集
*   默认值

## 数据集动画选项

Chart.js 为我们提供了以下可在数据集动画级别使用的选项 -

*   数据集.动画
*   选项.数据集.动画
*   选项.动画
*   覆盖.datasets.animation
*   默认数据集动画
*   默认动画

## 数据集元素级别选项

Chart.js 为我们提供了以下可在数据集元素级别使用的选项 -

*   数据集
*   选项.数据集
*   选项.数据集.元素
*   选项.元素
*   选项
*   覆盖.datasets
*   覆盖.datasets.elements
*   默认数据集
*   defaults.datasets.elements
*   默认元素
*   默认值

## 比例选项

Chart.js 为我们提供了以下比例选项 -

*   选项.scale
*   覆盖.scales
*   覆盖.datasets.elements
*   默认值.scales
*   默认值.scale

## 插件选项

Chart.js 为我们提供了以下插件选项，其中提供了路径数组来另外查找其选项 -

*   选项.scale
*   选项.插件[插件.id]
*   （选项。[...插件.additionalOptionScopes]）
*   覆盖[config.type].plugins[plugin.id]
*   defaults.plugins[插件.id]
*   （默认值。[...plugin.additionalOptionScopes]）

## 例子

让我们举一个例子，我们将在图表中使用各种**选项-**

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
         type: 'bar',
         data: {
            labels: ["HTML", "CSS", "JAVASCRIPT", "CHART.JS", "JQUERY", "BOOTSTRP"],
            datasets: [{
            label: "online tutorial subjects",
            data: [20, 40, 30, 35, 30, 20],
            backgroundColor: ['yellow', 'aqua', 'pink', 'lightgreen', 'lightblue', 'gold'],
            borderColor: ['red', 'blue', 'fuchsia', 'green', 'navy', 'black'],
            borderWidth: 2,
            }],
         },
         options: {
            responsive: false,
            layout: {
               padding: {
                  left: 40,
                  right: 40,
               }
            },
            plugins: {
               legend: {
                  labels: {
                     font: {
                        size: 25,
                        family: 'Helvetica',
                        style: 'bold',
                     }
                  }
               }
            }
         },
      });
   </script>
</body>
</html>

```

## 输出

以下输出图表显示了元素的填充和字体样式 -

![Chart.js 选项](img/797777e0b94c39de837a527404a093aa.png)