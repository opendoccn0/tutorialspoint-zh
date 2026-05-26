# Flex - 生命周期阶段

## Flex应用程序的生命周期

虽然您可以在不了解应用程序生命周期阶段的情况下构建 Flex 应用程序，但了解基本机制还是有好处的；事情发生的顺序。它将帮助您配置功能，例如在运行时加载其他 Flex 应用程序，并管理在运行时加载和卸载类库和资源的过程。

对 Flex 应用程序生命周期的充分了解将使您能够构建更好的应用程序并对其进行优化，因为您将知道在哪里以最佳方式运行代码。例如，如果您需要确保某些代码在预加载期间运行，您需要知道将该事件的代码放置在哪里。

![生命周期事件](img/db83d339d0939767515612884baf5bc9.png)

当我们在浏览器中加载 Flex 应用程序时，在 Flex 应用程序的生命周期中会发生以下事件。

以下是有关不同 Flex 生命周期事件的简要详细信息。

| 先生编号 | 活动及描述 |
| --- | --- |
| 1 | 预初始化：`mx.core.UIComponent.preinitialize`事件类型：`mx.events.FlexEvent.PREINITIALIZE`该事件在组件初始化序列开始时调度。当调度此事件时，组件处于非常原始的状态。许多组件（例如按钮控件）都会创建内部子组件来实现功能。例如，`Button`控件创建一个内部 UI `TextField`组件来表示其标签文本。当 Flex 调度预初始化事件时，组件的子组件（包括所有内部子组件）尚未创建。 |
| 2 | 初始化：`mx.core.UIComponent.initialize`事件类型：`mx.events.FlexEvent.INITIALIZE`该事件在预初始化阶段后调度。Flex框架在此阶段初始化该组件的内部结构。当组件添加到父组件时，此事件会自动触发。一般情况下不需要调用`initialize()`。 |
| 3 | 创建完成：`mx.core.UIComponent.creationComplete`事件类型：`mx.events.FlexEvent.CREATION_COMPLETE`当组件完成其构造、属性处理、测量、布局和绘图时调度此事件。此时，根据其可见属性，该组件即使已被绘制，也是不可见的。 |
| 4 | applicationComplete：`spark.components.Application.applicationComplete`事件类型：`mx.events.FlexEvent.APPLICATION_COMPLETE`在应用程序初始化后调度，由 `LayoutManager` 处理，并附加到显示列表。这是应用程序创建生命周期的最后一个事件，表示应用程序已完全加载。 |

## Flex生命周期示例

让我们按照以下步骤通过创建测试应用程序来了解 Flex 应用程序的测试生命周期 -

| 步 | 描述 |
| --- | --- |
| 1 | 在`packagecom`下创建一个名为`HelloWorld`的项目。`Tutorialspoint.client`如**Flex - 创建应用*程序一章中所述。 |
| 2 | 按如下所述修改`HelloWorld.mxml`。保持其余文件不变。 |
| 3 | 编译并运行应用程序以确保业务逻辑按照要求运行。 |

以下是修改后的 mxml 文件`src/com.tutorialspoint/HelloWorld.mxml`的内容。

```xml
<?xml version = "1.0" encoding = "utf-8"?>
<s:Application xmlns:fx = "http://ns.adobe.com/mxml/2009"
   xmlns:s = "library://ns.adobe.com/flex/spark"
   xmlns:mx = "library://ns.adobe.com/flex/mx"
   width = "100%" height = "100%" minWidth = "500" minHeight = "500"
   initialize = "reportEvent(event)"
   preinitialize = "reportEvent(event)"
   creationComplete = "reportEvent(event)"
   applicationComplete = "reportEvent(event)">

<fx:Style source = "/com/tutorialspoint/client/Style.css" />
   <fx:Script>
      <
![CDATA[
         import mx.controls.Alert;
         import mx.events.FlexEvent;

[Bindable]
         private var report:String = "";

private function reportEvent(event:FlexEvent):void {
            report += "\n" + (event.type + " event occured at: " 
            + getTimer()
 + " ms" + "\n");
         }
      ]]>
   </fx:Script>

<s:BorderContainer width = "500" height = "500" id = "mainContainer" 
      styleName = "container">
      <s:VGroup width = "100%" height = "100%" gap = "50" 
         horizontalAlign = "center" verticalAlign = "middle">
         <s:Label textAlign = "center" width="100%" id = "lblHeader"
         fontSize = "40" color = "0x777777" styleName = "heading" 
         text = "Life Cycle Events Demonstration" />
         <s:TextArea id = "reportText" text = "{report}" editable = "false" 
         width = "300" height = "200">				
         </s:TextArea>			
      </s:VGroup>	
   </s:BorderContainer>	
</s:Application>
```

准备好完成所有更改后，让我们在正常模式下编译并运行应用程序，就像我们在[Flex - 创建应用程序](/flex/flex_create_application.htm)一章中所做的那样。如果您的应用程序一切正常，它将产生以下结果：[[在线尝试](/flex/samples/CreateApplication.html)]

![Flex 应用程序生命周期](img/ccbb26a0c54529b4bc44eebce2f95f12.png)