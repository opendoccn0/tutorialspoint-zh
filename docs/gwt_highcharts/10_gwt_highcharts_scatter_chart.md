# GWT Highcharts - 散点图

* * *

以下是基本散点图的示例。

[我们已经在Highcharts 配置语法](/gwt_highcharts/gwt_highcharts_configuration_syntax.htm)章节中看到了用于绘制图表的配置。

下面给出了基本散点图的示例。

## 配置

现在让我们看看所采取的附加配置/步骤。

## 系列

将图表类型配置为基于散点图。**series.type**决定图表的系列类型。这里，默认值为“line”。

```
chart.addSeries(chart.createSeries()  
   .setName("Observations")  
   .setType(Type.SCATTER)  
   .setPoints(new Number[] {  
      1, 1.5, 2.8, 3.5, 3.9, 4.2  
   })  
);  

```

## 例子

***HelloWorld.java***

```
package com.tutorialspoint.client;

import org.moxieapps.gwt.highcharts.client.Chart;
import org.moxieapps.gwt.highcharts.client.Series.Type;

import com.google.gwt.core.client.EntryPoint;
import com.google.gwt.user.client.ui.RootPanel;

public class HelloWorld implements EntryPoint {
   public void onModuleLoad() {
      final Chart chart = new Chart()  
         .setChartTitleText("Scatter plot");  

      chart.getXAxis()  
         .setMin(-0.5)  
         .setMax(5.5);  

      chart.getYAxis()  
         .setMin(0);  

      chart.addSeries(chart.createSeries()  
         .setName("Observations")  
         .setType(Type.SCATTER)  
         .setPoints(new Number[] {  
            1, 1.5, 2.8, 3.5, 3.9, 4.2  
         })  
      );  
      RootPanel.get().add(chart);
   }
}

```

## 结果

验证结果。

![散点图](img/0f9acd5b65e318a2af6ed06f666cc5e1.png)