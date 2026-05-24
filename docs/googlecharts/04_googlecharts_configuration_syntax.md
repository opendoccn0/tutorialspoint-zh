# Google 图表 - 配置语法

* * *

在本章中，我们将展示使用 Google Chart API 绘制图表所需的配置。

## 第 1 步：创建 HTML 页面

使用 Google 图表库创建 HTML 页面。

*googlecharts_configuration.htm*

```
<html>
   <head>
      <title>Google Charts Tutorial</title>
      <script type = "text/javascript" src = "https://www.gstatic.com/charts/loader.js">
      </script>
      <script type = "text/javascript">
         google.charts.load('current', {packages: ['corechart']});     
      </script>
   </head>

   <body>
      <div id = "container" style = "width: 550px; height: 400px; margin: 0 auto">
      </div>
   </body>
</html>

```

这里**容器**div用于包含使用Google Chart库绘制的图表。这里我们使用 google.charts.load 方法加载最新版本的 corecharts API。

## 第 2 步：创建配置

Google Chart 库使用 json 语法使用非常简单的配置。

```
// Instantiate and draw the chart.
var chart = new google.visualization.PieChart(document.getElementById('container'));
chart.draw(data, options);

```

这里的 data 代表 json 数据，options 代表 Google Chart 库使用 draw() 方法通过容器 div 绘制图表的配置。现在我们将配置各种参数来创建所需的 json 字符串。

### 标题

配置图表的选项。

```
// Set chart options
var options = {'title':'Browser market shares at a specific website, 2014',
   'width':550,
   'height':400};

```

### 数据表

配置要在图表上显示的数据。DataTable是一个特殊的表结构集合，其中包含图表的数据。数据表的列代表图例，行代表相应的数据。addColumn() 方法用于添加列，其中第一个参数表示数据类型，第二个参数表示图例。addRows() 方法用于相应地添加行。

```
// Define the chart to be drawn.
var data = new google.visualization.DataTable();
data.addColumn('string', 'Browser');
data.addColumn('number', 'Percentage');
data.addRows([
   ['Firefox', 45.0],
   ['IE', 26.8],
   ['Chrome', 12.8],
   ['Safari', 8.5],
   ['Opera', 6.2],
   ['Others', 0.7]
]);

```

## 第三步：绘制图表

```
// Instantiate and draw the chart.
var chart = new google.visualization.PieChart(document.getElementById('container'));
chart.draw(data, options);

```

## 例子

以下是完整的示例 -

*googlecharts_configuration.htm*

[*现场演示*](http://tpcg.io/maisVF) *```
<html>
   <head>
      <title>Google Charts Tutorial</title>
      <script type = "text/javascript" src = "https://www.gstatic.com/charts/loader.js">
      </script>
      <script type = "text/javascript">
         google.charts.load('current', {packages: ['corechart']});     
      </script>
   </head>

   <body>
      <div id = "container" style = "width: 550px; height: 400px; margin: 0 auto">
      </div>
      <script language = "JavaScript">
         function drawChart() {
            // Define the chart to be drawn.
            var data = new google.visualization.DataTable();
            data.addColumn('string', 'Browser');
            data.addColumn('number', 'Percentage');
            data.addRows([
               ['Firefox', 45.0],
               ['IE', 26.8],
               ['Chrome', 12.8],
               ['Safari', 8.5],
               ['Opera', 6.2],
               ['Others', 0.7]
            ]);

            // Set chart options
            var options = {'title':'Browser market shares at a specific website, 2014', 'width':550, 'height':400};

            // Instantiate and draw the chart.
            var chart = new google.visualization.PieChart(document.getElementById ('container'));
            chart.draw(data, options);
         }
         google.charts.setOnLoadCallback(drawChart);
      </script>
   </body>
</html>

```

当Google Chart库完全加载时，以下代码调用drawChart函数来绘制图表。

```
google.charts.setOnLoadCallback(drawChart);

```

## 结果

验证结果。

[/googlecharts/src/googlecharts_configuration.htm](/googlecharts/src/googlecharts_configuration.htm)*