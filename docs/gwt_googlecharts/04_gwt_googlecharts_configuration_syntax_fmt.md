# GWT Google Charts - 配置语法

在本章中，我们将展示使用 GWT 中的 Google Charts API 绘制图表所需的配置。

## 第 1 步：创建 GWT 应用程序

按照以下步骤更新我们在 GWT - 创建应用程序章节中创建的 GWT 应用程序 -

| 步 | 描述 |
| --- | --- |
| 1 | 按照 GWT - 创建应用程序章节中的说明，在 `com.tutorialspoint` 包下创建一个名为 `HelloWorld` 的项目。 |
| 2 | 如下所述修改 `HelloWorld.gwt.xml`、`HelloWorld.html` 和 `HelloWorld.java`。保持其余文件不变。 |
| 3 | 编译并运行应用程序以验证实现逻辑的结果。 |

以下是修改后的模块描述符 `src/com.tutorialspoint/HelloWorld.gwt.xml` 的内容。

```xml
<?xml version = "1.0" encoding = "UTF-8"?>
<module rename-to = 'helloworld'>
   <inherits name = 'com.google.gwt.user.User'/>
   <inherits name = 'com.google.gwt.user.theme.clean.Clean'/>
   <entry-point class = 'com.tutorialspoint.client.HelloWorld'/>
   <inherits name="com.googlecode.gwt.charts.Charts"/>
   <source path = 'client'/>
   <source path = 'shared'/>
</module>
```

以下是修改后的 HTML 主机文件 `war/HelloWorld.html` 的内容。

```html
<html>
   <head>
      <title>GWT Highcharts Showcase</title>
      <link rel = "stylesheet" href = "HelloWorld.css"/>
      <script language = "javascript" src = "helloworld/helloworld.nocache.js">
   </head>
   <body>    
   </body>
</html>
```

了解配置后，我们最终会看到更新后的 `HelloWorld.java`。

## 第 2 步：创建配置

### 加载库并创建图表

使用 `ChartLoader` 加载库，然后创建图表。

```java
ChartLoader chartLoader = new ChartLoader(ChartPackage.CORECHART);
chartLoader.loadApi(new Runnable() {
   public void run() {
      // Create and attach the chart
      PieChart chart = new PieChart();           
   } 
});
```

### 数据表

通过创建数据表来配置详细信息。

```java
// Prepare the data
DataTable data = DataTable.create();
data.addColumn(ColumnType.STRING, "Browser");
data.addColumn(ColumnType.NUMBER, "Percentage");
data.addRow("Firefox", 45.0);
data.addRow("IE", 26.8);
data.addRow("Chrome", 12.8);
data.addRow("Safari", 8.5);
data.addRow("Opera", 6.2);
data.addRow("Others", 0.7);

// Draw the chart
chart.draw(data);
```

### 尺寸

配置要设置的宽度和高度。

```java
chart.setWidth("700px");
chart.setHeight("700px");
```

## 步骤 3：将图表添加到父面板

我们将图表添加到根面板。

```java
RootPanel.get().add(chart);
```

### 例子

考虑以下示例以进一步理解配置语法 -

`HelloWorld.java`

```java
package com.tutorialspoint.client;

import com.google.gwt.core.client.EntryPoint;
import com.google.gwt.user.client.ui.RootPanel;
import com.googlecode.gwt.charts.client.ChartLoader;
import com.googlecode.gwt.charts.client.ChartPackage;
import com.googlecode.gwt.charts.client.ColumnType;
import com.googlecode.gwt.charts.client.DataTable;
import com.googlecode.gwt.charts.client.corechart.PieChart;

public class HelloWorld implements EntryPoint {
   private PieChart chart;

   private void initialize() {
      ChartLoader chartLoader = new ChartLoader(ChartPackage.CORECHART);
      chartLoader.loadApi(new Runnable() {
         public void run() {
            // Create and attach the chart
            chart = new PieChart();
            RootPanel.get().add(chart);
            draw();
         }
      });
   }
   private void draw() {
      // Prepare the data
      DataTable data = DataTable.create();
      data.addColumn(ColumnType.STRING, "Browser");
      data.addColumn(ColumnType.NUMBER, "Percentage");
      data.addRow("Firefox", 45.0);
      data.addRow("IE", 26.8);
      data.addRow("Chrome", 12.8);
      data.addRow("Safari", 8.5);
      data.addRow("Opera", 6.2);
      data.addRow("Others", 0.7);

      // Draw the chart
      chart.draw(data);
      chart.setWidth("400px");
      chart.setHeight("400px");
   }
   public void onModuleLoad() {
      initialize();
   }
}
```

### 结果

验证结果。

![基本饼图](img/7d53d8714f5813f91834225e7cf3b589.png)