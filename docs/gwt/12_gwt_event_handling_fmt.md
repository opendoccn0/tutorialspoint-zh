# GWT - 事件处理

GWT 提供了类似于 Java AWT 或 SWING 用户界面框架的事件处理程序模型。

*   侦听器接口定义小部件调用以宣布事件的一个或多个方法。GWT 提供了与各种可能的事件相对应的接口列表。
*   希望接收特定类型事件的类实现关联的处理程序接口，然后将对其自身的引用传递给小部件以订阅一组事件。

例如，`Button`类发布单击事件，因此您必须编写一个类来实现`ClickHandler`来处理单击事件。

## 事件处理程序接口

所有 GWT 事件处理程序都从`EventHandler`接口扩展，每个处理程序只有一个带有单个参数的方法。该参数始终是关联事件类型的对象。每个`Event`对象都有许多方法来操作传递的事件对象。例如，对于单击事件，您必须按如下方式编写处理程序 -

```
/**
 * create a custom click handler which will call 
 * onClick method when button is clicked.
 */
public class MyClickHandler implements ClickHandler {
   @Override
   public void onClick(ClickEvent event) {
      Window.alert("Hello World!");
   }
}
```

现在，任何希望接收单击事件的类都将调用`addClickHandler()`来注册事件处理程序，如下所示 -

```
/**
 * create button and attach click handler
 */
Button button = new Button("Click Me!");
button.addClickHandler(new MyClickHandler());
```

每个支持事件类型的小部件都将具有 `HandlerRegistration addFooHandler(FooEvent)` 形式的方法，其中 `Foo` 是实际事件，如 `Click`、`Error`、`KeyPress` 等。

以下是重要的 GWT 事件处理程序以及关联事件和处理程序注册方法的列表 -

| 序号 | 事件接口 | 活动方式及说明 |
| :--- | :--- | :--- |
| 1 | `BeforeSelectionHandler<I>` | `void onBeforeSelection(BeforeSelectionEvent<I> event);` 在触发 `BeforeSelectionEvent` 时调用。 |
| 2 | `BlurHandler` | `void onBlur(BlurEvent event);` 当 `BlurEvent` 被触发时调用。 |
| 3 | `ChangeHandler` | `void onChange(ChangeEvent event);` 当触发 `ChangeEvent` 时调用。 |
| 4 | `ClickHandler` | `void onClick(ClickEvent event);` 当触发本机单击事件时调用。 |
| 5 | `CloseHandler<T>` | `void onClose(CloseEvent<T> event);` 当 `CloseEvent` 被触发时调用。 |
| 6 | `ContextMenuHandler` | `void onContextMenu(ContextMenuEvent event);` 当触发本机上下文菜单事件时调用。 |
| 7 | `DoubleClickHandler` | `void onDoubleClick(DoubleClickEvent event);` 当双击事件被触发时调用。 |
| 8 | `ErrorHandler` | `void onError(ErrorEvent event);` 当 `ErrorEvent` 被触发时调用。 |
| 9 | `FocusHandler` | `void onFocus(FocusEvent event);` 当 `FocusEvent` 被触发时调用。 |
| 10 | `FormPanel.SubmitCompleteHandler` | `void onSubmitComplete(FormPanel.SubmitCompleteEvent event);` 表单提交成功后触发。 |
| 11 | `FormPanel.SubmitHandler` | `void onSubmit(FormPanel.SubmitEvent event);` 提交表单时触发。 |
| 12 | `KeyDownHandler` | `void onKeyDown(KeyDownEvent event);` 当 `KeyDownEvent` 被触发时调用。 |
| 13 | `KeyPressHandler` | `void onKeyPress(KeyPressEvent event);` 当 `KeyPressEvent` 被触发时调用。 |
| 14 | `KeyUpHandler` | `void onKeyUp(KeyUpEvent event);` 当 `KeyUpEvent` 被触发时调用。 |
| 15 | `LoadHandler` | `void onLoad(LoadEvent event);` 当 `LoadEvent` 被触发时调用。 |
| 16 | `MouseDownHandler` | `void onMouseDown(MouseDownEvent event);` 当 `MouseDown` 被触发时调用。 |
| 17 | `MouseMoveHandler` | `void onMouseMove(MouseMoveEvent event);` 当 `MouseMoveEvent` 被触发时调用。 |
| 18 | `MouseOutHandler` | `void onMouseOut(MouseOutEvent event);` 当 `MouseOutEvent` 被触发时调用。 |
| 19 | `MouseOverHandler` | `void onMouseOver(MouseOverEvent event);` 当 `MouseOverEvent` 被触发时调用。 |
| 20 | `MouseUpHandler` | `void onMouseUp(MouseUpEvent event);` 当 `MouseUpEvent` 被触发时调用。 |
| 21 | `MouseWheelHandler` | `void onMouseWheel(MouseWheelEvent event);` 当 `MouseWheelEvent` 被触发时调用。 |
| 22 | `ResizeHandler` | `void onResize(ResizeEvent event);` 当小部件调整大小时触发。 |
| 23 | `ScrollHandler` | `void onScroll(ScrollEvent event);` 当 `ScrollEvent` 被触发时调用。 |
| 24 | `SelectionHandler<I>` | `void onSelection(SelectionEvent<I> event);` 当 `SelectionEvent` 被触发时调用。 |
| 25 | `ValueChangeHandler<I>` | `void onValueChange(ValueChangeEvent<I> event);` 当 `ValueChangeEvent` 被触发时调用。 |
| 26 | `Window.ClosingHandler` | `void onWindowClosing(Window.ClosingEvent event);` 在浏览器窗口关闭或导航到其他站点之前触发。 |
| 27 | `Window.ScrollHandler` | `void onWindowScroll(Window.ScrollEvent event);` 当浏览器窗口滚动时触发。 |

## 事件方法

如前所述，每个处理程序都有一个带有单个参数的方法，用于保存事件对象，例如 `void onClick(ClickEvent event)` 或 `void onKeyDown(KeyDownEvent event)`。`ClickEvent` 和 `KeyDownEvent` 等事件对象有一些常用方法，如下所示 -

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `protected void dispatch(ClickHandler handler)` 此方法只能由 `HandlerManager` 调用。 |
| 2 | `DomEvent.Type<FooHandler> getAssociatedType()` 此方法返回用于注册 `Foo` 事件的类型。 |
| 3 | `static DomEvent.Type<FooHandler> getType()` 此方法获取与 `Foo` 事件关联的事件类型。 |
| 4 | `public java.lang.Object getSource()` 此方法返回最后触发此事件的源。 |
| 5 | `protected final boolean isLive()` 此方法返回事件是否处于活动状态。 |
| 6 | `protected void kill()` 该方法终止事件。 |

## 例子

此示例将引导您完成简单的步骤，展示 GWT 中 `Click` 事件和 `KeyDown` 事件处理的用法。按照以下步骤更新我们在 *GWT - 创建应用程序* 章节中创建的 GWT 应用程序 -

| 步骤 | 描述 |
| :--- | :--- |
| 1 | 按照 *GWT - 创建应用程序* 章节中的说明，在 `com.tutorialspoint` 包下创建一个名为 `HelloWorld` 的项目。 |
| 2 | 如下所述修改 `HelloWorld.gwt.xml`、`HelloWorld.css`、`HelloWorld.html` 和 `HelloWorld.java`。保持其余文件不变。 |
| 3 | 编译并运行应用程序以验证实现逻辑的结果。 |

以下是修改后的模块描述符 `src/com.tutorialspoint/HelloWorld.gwt.xml` 的内容。

```
<?xml version = "1.0" encoding = "UTF-8"?>
<module rename-to = 'helloworld'>
   <!-- Inherit the core Web Toolkit stuff.                        -->
   <inherits name = 'com.google.gwt.user.User'/>

   <!-- Inherit the default GWT style sheet.                       -->
   <inherits name = 'com.google.gwt.user.theme.clean.Clean'/>

   <!-- Specify the app entry point class.                         -->
   <entry-point class = 'com.tutorialspoint.client.HelloWorld'/>

   <!-- Specify the paths for translatable code                    -->
   <source path = 'client'/>
   <source path = 'shared'/>
</module>
```

以下是修改后的样式表文件 `war/HelloWorld.css` 的内容。

```
body {
   text-align: center;
   font-family: verdana, sans-serif;
}

h1 {
   font-size: 2em;
   font-weight: bold;
   color: #777777;
   margin: 40px 0px 70px;
   text-align: center;
}
```

以下是修改后的 HTML 主机文件 `war/HelloWorld.html` 的内容。

```
<html>
   <head>
      <title>Hello World</title>
      <link rel = "stylesheet" href = "HelloWorld.css"/>
      <script language = "javascript" src = "helloworld/helloworld.nocache.js">
      </script>
   </head>
   <body>
      <h1>Event Handling Demonstration</h1>
      <div id = "gwtContainer"></div>
   </body>
</html>
```

让我们了解 Java 文件 `src/com.tutorialspoint/HelloWorld.java` 的以下内容，它将演示 GWT 中事件处理的使用。

```
package com.tutorialspoint.client;

import com.google.gwt.core.client.EntryPoint;
import com.google.gwt.event.dom.client.ClickEvent;
import com.google.gwt.event.dom.client.ClickHandler;
import com.google.gwt.event.dom.client.KeyCodes;
import com.google.gwt.event.dom.client.KeyDownEvent;
import com.google.gwt.event.dom.client.KeyDownHandler;
import com.google.gwt.user.client.Window;
import com.google.gwt.user.client.ui.Button;
import com.google.gwt.user.client.ui.DecoratorPanel;
import com.google.gwt.user.client.ui.HasHorizontalAlignment;
import com.google.gwt.user.client.ui.RootPanel;
import com.google.gwt.user.client.ui.TextBox;
import com.google.gwt.user.client.ui.VerticalPanel;

public class HelloWorld implements EntryPoint {
   public void onModuleLoad() {
      /**
       * create textbox and attach key down handler
       */
      TextBox textBox = new TextBox(); 
      textBox.addKeyDownHandler(new MyKeyDownHandler());

      /**
       * create button and attach click handler
       */
      Button button = new Button("Click Me!");
      button.addClickHandler(new MyClickHandler());

      VerticalPanel panel = new VerticalPanel();
      panel.setSpacing(10);
      panel.setHorizontalAlignment(HasHorizontalAlignment.ALIGN_CENTER);
      panel.setSize("300", "100");
      panel.add(textBox);
      panel.add(button);

      DecoratorPanel decoratorPanel = new DecoratorPanel();
      decoratorPanel.add(panel);
      RootPanel.get("gwtContainer").add(decoratorPanel);
   }

   /** 
    * create a custom click handler which will call 
    * onClick method when button is clicked.
    */
   private class MyClickHandler implements ClickHandler {
      @Override
      public void onClick(ClickEvent event) {
         Window.alert("Hello World!");
      }
   }

   /**
    * create a custom key down handler which will call 
    * onKeyDown method when a key is down in textbox.
    */
   private class MyKeyDownHandler implements KeyDownHandler {
      @Override
      public void onKeyDown(KeyDownEvent event) {
         if(event.getNativeKeyCode() == KeyCodes.KEY_ENTER){
            Window.alert(((TextBox)event.getSource()).getValue());
         }
      }
   }
}
```

准备好完成所有更改后，让我们在开发模式下编译并运行应用程序，就像我们在 [GWT - 创建应用程序](/gwt/gwt_create_application.htm) 章节中所做的那样。如果您的应用程序一切正常，这将产生以下结果 -

![GWT 事件处理](img/c176b17d89ae94fcc7c0a6dbaadd814d.png)