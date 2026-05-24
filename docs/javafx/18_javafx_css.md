# JavaFX-CSS

* * *

**层叠样式表**，也称为 CSS，是一种简单的设计语言，旨在简化使网页呈现的过程。

CSS 处理网页的外观和感觉部分。使用CSS，您可以控制文本的颜色、字体样式、段落间距、列的大小和布局。除此之外，您还可以控制使用的背景图像或颜色、布局设计、不同设备和屏幕尺寸的显示变化以及各种其他效果。

## JavaFX 中的 CSS

JavaFX 为您提供了使用 CSS 来增强应用程序外观的便利。包**javafx.css**包含用于将 CSS 应用到 JavaFX 应用程序的类。

CSS 由浏览器解释的样式规则组成，然后应用于文档中的相应元素。

样式规则由三部分组成，它们是 -

*   **选择器**- 选择器是一个将应用样式的 HTML 标签。这可以是任何标签，例如**<h1>**或**<table>**等。

*   **属性**- 属性是 HTML 标记的一种属性。简单来说，所有 HTML 属性都转换为 CSS 属性。它们可以是颜色、**边框**等。

*   **值**- 值分配给属性。例如，颜色属性的值可以是**red**或**#F1F1F1**等。

您可以将 CSS 样式规则语法设置如下 -

```
selector { property: value }

```

![CSS 样式](img/42bb3ec31490c1cc137e37a5b9569045.png)

JavaFX 使用的默认样式表是**modena.css**。它可以在 JavaFX 运行时 jar 中找到。

### 添加您自己的样式表

您可以将自己的样式表添加到 JavaFX 中的场景中，如下所示 -

```
Scene scene = new Scene(new Group(), 500, 400); 
scene.getStylesheets().add("path/stylesheet.css");

```

### 添加内联样式表

**您还可以使用setStyle()**方法添加内联样式。这些样式仅由键值对组成，并且适用于设置它们的节点。以下是为按钮设置内联样式表的示例代码。

```
.button { 
   -fx-background-color: red; 
   -fx-text-fill: white; 
}

```

### 例子

假设我们开发了一个 JavaFX 应用程序，它显示一个带有文本字段、密码字段和两个按钮的表单。默认情况下，此表单如下图所示 -

![网格面板](img/ed253642ecd09831aa101e96e6c11d73.png)

以下程序是一个示例，演示了如何在 JavaFX 中向上述应用程序添加样式。

将此代码保存在名为**CssExample.java的文件中**

```
import javafx.application.Application; 
import static javafx.application.Application.launch; 
import javafx.geometry.Insets; 
import javafx.geometry.Pos; 
import javafx.scene.Scene; 
import javafx.scene.control.Button; 
import javafx.scene.control.PasswordField; 
import javafx.scene.layout.GridPane; 
import javafx.scene.text.Text; 
import javafx.scene.control.TextField; 
import javafx.stage.Stage;  

public class CssExample extends Application { 
   @Override 
   public void start(Stage stage) {      
      //creating label email 
      Text text1 = new Text("Email");       

      //creating label password 
      Text text2 = new Text("Password"); 

      //Creating Text Filed for email        
      TextField textField1 = new TextField();       

      //Creating Text Filed for password        
      PasswordField textField2 = new PasswordField();  

      //Creating Buttons 
      Button button1 = new Button("Submit"); 
      Button button2 = new Button("Clear");  

      //Creating a Grid Pane 
      GridPane gridPane = new GridPane();    

      //Setting size for the pane 
      gridPane.setMinSize(400, 200);

      //Setting the padding  
      gridPane.setPadding(new Insets(10, 10, 10, 10)); 

      //Setting the vertical and horizontal gaps between the columns 
      gridPane.setVgap(5); 
      gridPane.setHgap(5);       

      //Setting the Grid alignment 
      gridPane.setAlignment(Pos.CENTER); 

      //Arranging all the nodes in the grid 
      gridPane.add(text1, 0, 0); 
      gridPane.add(textField1, 1, 0); 
      gridPane.add(text2, 0, 1);       
      gridPane.add(textField2, 1, 1); 
      gridPane.add(button1, 0, 2); 
      gridPane.add(button2, 1, 2); 

      //Styling nodes  
      button1.setStyle("-fx-background-color: darkslateblue; -fx-text-fill: white;"); 
      button2.setStyle("-fx-background-color: darkslateblue; -fx-text-fill: white;"); 

      text1.setStyle("-fx-font: normal bold 20px 'serif' "); 
      text2.setStyle("-fx-font: normal bold 20px 'serif' ");  
      gridPane.setStyle("-fx-background-color: BEIGE;"); 

      // Creating a scene object 
      Scene scene = new Scene(gridPane); 

      // Setting title to the Stage   
      stage.setTitle("CSS Example"); 

      // Adding scene to the stage 
      stage.setScene(scene);

      //Displaying the contents of the stage 
      stage.show(); 
   } 
   public static void main(String args[]){ 
      launch(args); 
   } 
}

```

使用以下命令从命令提示符编译并执行保存的 java 文件。

```
javac CssExample.java 
java CssExample

```

执行时，上述程序会生成一个 JavaFX 窗口，如下所示。

![CSS 示例](img/58ed72108a5803c7352de6d99c7a3e5d.png)