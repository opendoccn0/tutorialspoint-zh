# SAP 脚本 - 在系统中创建脚本

* * *

要启动脚本，您必须运行事务**SE71**，这将打开表单绘制器。

在 Form Painter 的请求屏幕中，在“表单”和“语言”字段中分别输入 SAPscript 表单的名称和语言。让我们在这些字段中分别输入“RVINVOICE01”和“EN”。

![RVINVOICE01](img/c5a3445d16f466c69cb7fb23d3976266.png)

段落提供格式化文本段落和字体所需的所有信息。要创建段落，请单击“段落格式”选项卡，如以下屏幕截图所示。

输入左边距、右边距、对齐方式和行间距来定义段落格式。

![段落格式](img/3cc175b2e804a88b2b7217176e66d81c.png)

单击“字符格式”选项卡可输入字符格式和含义，如以下屏幕截图所示。

![格式选项卡](img/da6495b652a14cbf8ce88471a98fa272.png)

输入以下格式选项设置 -

*   格式
*   意义
*   尺寸

![格式选项](img/8462702a96ca533a404e763f41a8c60f.png)

然后，您必须定义文档的布局。单击“布局”选项卡来设计窗口。

![布局文件](img/0143c0f1018b52b5e57a8c8ca2c68b91.png)

使用Layout，提供了一个GUI编辑器，您可以在其中拖动窗口位置，并且易于使用。

默认情况下，您可以在布局中看到主窗口。要创建新窗口，您可以右键单击“布局”→“创建窗口”，如下面的屏幕截图所示。

![图形用户界面编辑器](img/c87cd816525063fddb572aa3d73d8919.png)

您还可以将图形/徽标添加到布局部分。转到“窗口”选项卡旁边的“图表”按钮并输入详细信息。

![标识](img/c3a60f991bcb2385dd193e4e6f4626ea.png)

要在相应窗口上创建元素，请单击编辑文本按钮。

您可以在Transaction SE38下定义一个驱动程序来调用该脚本。使用功能模块来定义调用程序 -

*   START_FORM
*   WRITE_FORM
*   END_FORM
*   CLOSE_FORM

您可以通过这种方式开发脚本、添加多个窗口以及定义表单的段落和布局。

```
Form OPEN_FORM 
CALL FUNCTION 'OPEN_FORM' 
EXPORTING 
Form        = 'FormName' 
Endform                    “OPEN_FORM 

```

```
Form START_FORM  
CALL FUNCTION 'START_FORM' 
EXPORTING 
Form        = 'FormName'. 
Endform                    “START_FORM 

```

```
CALL FUNCTION 'WRITE_FORM' 
EXPORTING 
Window      = 'GRAPHNAME’ 

```

```
CALL FUNCTION 'WRITE_FORM' 
EXPORTING 
Element     = 'ELEMENTNAME' 
FUNCTION    = 'SET' 
TYPE        = 'BODY' 
Window      = 'MAIN’ 
endform.                   " WRITE_FORM 

```

```
CALL FUNCTION 'END_FORM' 
IMPORTING 
RESULT      = 
EXCEPTIONS 
UNOPENED    =  1 
OTHERS      =  5 
endform.                    " END_FORM 

```

```
CALL FUNCTION 'CLOSE_FORM'  
IMPORTING 
RESULT      = 
EXCEPTIONS 
UNOPENED    =  1 
OTHERS      =  5 
endform.                    "CLOSE-FORM 

```