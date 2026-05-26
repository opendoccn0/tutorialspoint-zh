# JFreeChart - 饼图

在饼图中，每个扇形的弧长与其代表的数量成正比。本章演示如何使用`JFreeChart`从给定的业务数据集创建饼图。

## 业务数据

以下示例借助饼图描述了移动销售。以下是不同移动品牌及其销量（每天的数量）的列表。

| 序列号 | 手机品牌 | 销售额（每天单位） |
| --- | --- | --- |
| 1 | IPhone 5S | 20 |
| 2 | 三星大酒店 | 20 |
| 3 | 摩托G | 40 |
| 4 | 诺基亚Lumia | 10 |

## 基于AWT的应用程序

以下是使用上述信息创建饼图的代码。此代码可帮助您在任何基于`AWT`的应用程序中嵌入饼图。

```java
import javax.swing.JPanel;

import org.jfree.chart.ChartFactory;
import org.jfree.chart.ChartPanel;
import org.jfree.chart.JFreeChart;
import org.jfree.data.general.DefaultPieDataset;
import org.jfree.data.general.PieDataset;
import org.jfree.ui.ApplicationFrame;
import org.jfree.ui.RefineryUtilities;

public class PieChart_AWT extends ApplicationFrame {

   public PieChart_AWT( String title ) {
      super( title ); 
      setContentPane(createDemoPanel( ));
   }

   private static PieDataset createDataset( ) {
      DefaultPieDataset dataset = new DefaultPieDataset( );
      dataset.setValue( "IPhone 5s" , new Double( 20 ) );  
      dataset.setValue( "SamSung Grand" , new Double( 20 ) );   
      dataset.setValue( "MotoG" , new Double( 40 ) );    
      dataset.setValue( "Nokia Lumia" , new Double( 10 ) );  
      return dataset;         
   }

   private static JFreeChart createChart( PieDataset dataset ) {
      JFreeChart chart = ChartFactory.createPieChart(      
         "Mobile Sales",   // chart title 
         dataset,          // data    
         true,             // include legend   
         true, 
         false);

      return chart;
   }

   public static JPanel createDemoPanel( ) {
      JFreeChart chart = createChart(createDataset( ) );  
      return new ChartPanel( chart ); 
   }

   public static void main( String[ ] args ) {
      PieChart_AWT demo = new PieChart_AWT( "Mobile Sales" );  
      demo.setSize( 560 , 367 );    
      RefineryUtilities.centerFrameOnScreen( demo );    
      demo.setVisible( true ); 
   }
}
```

让我们将上述`Java`代码保留在`PieChart_AWT.java`文件中，然后根据提示的命令编译并运行它：

```bash
$javac PieChart_AWT.java  
$java PieChart_AWT
```

如果一切正常，它将编译并运行以生成以下饼图 -

![JFreeChart 饼图](img/f9d34ab7cc99cf5b80858234934fe8bc.png)

如果您不需要将图表嵌入到任何应用程序中，则可以在命令提示符下创建图表图像。`JFreeChart`允许您以`JPG`或`PNG`格式保存图表图像。

## JPEG 图像创建

让我们重写上面的示例以从命令行生成`JPEG`图像。以下是`JFreeChart`库提供的两个`API`，您可以根据需要使用它们生成`PNG`或`JPEG`图像。

*   `saveChartAsPNG()` - 以`PNG`格式保存图像的`API`。
*   `saveChartAsJPEG()` - 以`JPEG`格式保存图像的`API`。

```java
import java.io.*;

import org.jfree.chart.ChartUtilities;
import org.jfree.chart.ChartFactory;
import org.jfree.chart.JFreeChart;
import org.jfree.data.general.DefaultPieDataset;

public class PieChart {

   public static void main( String[ ] args ) throws Exception {
      DefaultPieDataset dataset = new DefaultPieDataset( );
      dataset.setValue("IPhone 5s", new Double( 20 ) );
      dataset.setValue("SamSung Grand", new Double( 20 ) );
      dataset.setValue("MotoG", new Double( 40 ) );
      dataset.setValue("Nokia Lumia", new Double( 10 ) );

      JFreeChart chart = ChartFactory.createPieChart(
         "Mobile Sales",   // chart title
         dataset,          // data
         true,             // include legend
         true,
         false);

      int width = 640;   /* Width of the image */
      int height = 480;  /* Height of the image */ 
      File pieChart = new File( "PieChart.jpeg" ); 
      ChartUtilities.saveChartAsJPEG( pieChart , chart , width , height );
   }
}
```

让我们将上述`Java`代码保留在`PieChart.java`文件中，然后根据提示的命令编译并运行它：

```bash
$javac PieChart.java  
$java PieChart
```

如果一切正常，它将编译并运行以在当前目录中创建一个名为`PieChart.jpeg`的`JPEG`图像文件。