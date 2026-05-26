# Flex - 调试应用程序

Flex 提供了出色的 Flex 代码调试能力，Flash Builder 4 具有出色的内置调试器和调试视角支持。

*   在调试模式下，Flex 应用程序在 Flash Builder 4 中内置的 Flash Player 调试器版本上运行，该版本支持调试功能。
*   因此开发人员可以在 Flash Builder 中获得简单且内置的调试配置。

在本文中，我们将演示使用 Flash Builder 调试 Flex Client 代码的用法。我们将完成以下任务：

*   在代码中设置断点并在断点资源管理器中查看它们。
*   在调试过程中逐行单步执行代码。
*   查看变量的值。
*   检查所有变量的值。
*   检查表达式的值。
*   显示挂起线程的堆栈帧。

## 调试示例

| 步 | 描述 |
| --- | --- |
| 1 | 按照*Flex - 创建应用程序*一章中的说明，在`com.tutorialspoint.client`包下创建一个名为`HelloWorld`的项目。 |
| 2 | 按如下所述修改`HelloWorld.mxml`。保持其余文件不变。 |
| 3 | 编译并运行应用程序以确保业务逻辑按照要求运行。 |

以下是修改后的 mxml 文件`src/com.tutorialspoint/HelloWorld.mxml`的内容。

```xml
<?xml version = "1.0" encoding = "utf-8"?>
<s:Application xmlns:fx = "http://ns.adobe.com/mxml/2009" 
   xmlns:s = "library://ns.adobe.com/flex/spark" 
   xmlns:mx = "library://ns.adobe.com/flex/mx"
   width = "100%" height = "100%"
   minWidth = "500" minHeight = "500" 
   initialize = "application_initializeHandler(event)">

<fx:Style source = "/com/tutorialspoint/client/Style.css" />
   <fx:Script>
      <![CDATA[
         import mx.controls.Alert;
         import mx.events.FlexEvent;
         protected function btnClickMe_clickHandler(event:MouseEvent):void {
            Alert.show("Hello World!");
         }

         protected function application_initializeHandler(event:FlexEvent):void {
            lblHeader.text = "My Hello World Application";
         }
      ]]>
   </fx:Script>

   <s:BorderContainer width = "500" height = "500" id = "mainContainer"
      styleName = "container">
      <s:VGroup width = "100%" height = "100%" gap = "50" horizontalAlign = "center"
         verticalAlign = "middle">
         <s:Label id = "lblHeader" fontSize = "40" color = "0x777777"
            styleName = "heading" />
         <s:Button label = "Click Me!" id = "btnClickMe"
            click = "btnClickMe_clickHandler(event)" styleName = "button" />
      </s:VGroup>
   </s:BorderContainer>
</s:Application>
```

准备好完成所有更改后，让我们在正常模式下进行编译，就像我们在[Flex - 创建应用程序](/flex/flex_create_application.htm)章节中所做的那样。

### 第 1 步 - 放置断点

在`HelloWorld.mxml`的`application_initializeHandler`的第一行放置断点。

![Flex 应用断点](img/77b0806c0c5de8fb88a92440747e7e71.png)

### 第 2 步 - 调试应用程序

现在单击![调试应用程序](img/c5431055b6f755a085e3e5c7baa2bf32.png)“调试应用程序”菜单并选择“HelloWorld”应用程序来调试应用程序。

![灵活的调试按钮](img/d77f6c7985c48533cd157de2a70693d1.png)

如果一切正常，应用程序将在浏览器中启动，您将在 Flash Builder 控制台中看到以下调试日志。

```
[SWF] \HelloWorld\bin-debug\HelloWorld.swf 
- 181,509 bytes after decompression
[SWF] \HelloWorld\bin-debug\HelloWorld.swf\[[DYNAMIC]]\1 
- 763,122 bytes after decompression
[SWF] \HelloWorld\bin-debug\HelloWorld.swf\[[DYNAMIC]]\2 
- 1,221,837 bytes after decompression
[SWF] \HelloWorld\bin-debug\HelloWorld.swf\[[DYNAMIC]]\3 
- 1,136,788 bytes after decompression
[SWF] \HelloWorld\bin-debug\HelloWorld.swf\[[DYNAMIC]]\4 
- 2,019,570 bytes after decompression
[SWF] \HelloWorld\bin-debug\HelloWorld.swf\[[DYNAMIC]]\5 
- 318,334 bytes after decompression
```

应用程序启动后，您将看到焦点位于 Flash Builder 断点上，因为我们已将断点放置在`application_initializeHandler`方法的第一行上。

![Flex 调试应用程序](img/e755b97ddec2df4cec9a04d0a4a29fcf.png)

您可以看到挂起线程的堆栈跟踪。

![Flex 调试堆栈跟踪](img/8f8d965593ff8d49704fbe6e282a4cb4.png)

您可以查看表达式的值。

![Flex 调试表达式](img/4c5c43fc9f04ca0e7e2465f2ed351408.png)

您可以看到放置的断点列表。

![Flex 调试断点](img/46692f9e9bfe164fcea4aa658c2772cb.png)

现在继续按 F6 直到到达`application_initializeHandler()`方法的最后一行。作为功能键的参考，F6 逐行检查代码，F5 进一步深入，F8 将恢复应用程序。现在您可以看到`application_initializeHandler()`方法的所有变量的值列表。

![Flex 调试变量](img/d675bd39a23417edc3cdc78e93e72782.png)

现在您可以看到可以像调试 Java 应用程序一样调试 Flex 代码。在任意行放置断点并发挥 Flex 的调试功能。