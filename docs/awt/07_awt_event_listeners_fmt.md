# AWT 事件监听器

---

事件监听器代表负责处理事件的接口。Java 为我们提供了各种事件监听器类，但我们将讨论那些更常用的。事件侦听器方法的每个方法都有一个作为对象的参数，该对象是`EventObject`类的子类。例如，鼠标事件侦听器方法将接受`MouseEvent`的实例，其中`MouseEvent`派生自`EventObject`。

## 事件监听器接口

它是一个标记接口，每个监听器接口都必须扩展该接口。该类定义在`java.util`包中。

## 类声明

以下是`java.util.EventListener`接口的声明：

```
public interface EventListener
```

## AWT 事件监听器接口

以下是常用事件侦听器的列表。

| 先生。没有。 | 控制与描述 |
| --- | --- |
| 1 | [动作监听器](/awt/awt_action_listener.htm)该接口用于接收动作事件。 |
| 2 | [组件监听器](/awt/awt_component_listener.htm)该接口用于接收组件事件。 |
| 3 | [项目监听器](/awt/awt_item_listener.htm)该接口用于接收item事件。 |
| 4 | [按键监听器](/awt/awt_key_listener.htm)该接口用于接收按键事件。 |
| 5 | [鼠标监听器](/awt/awt_mouse_listener.htm)该接口用于接收鼠标事件。 |
| 6 | [文本监听器](/awt/awt_text_listener.htm)该接口用于接收文本事件。 |
| 7 | [窗口监听器](/awt/awt_window_listener.htm)该接口用于接收窗口事件。 |
| 8 | [调整监听器](/awt/awt_adjustment_listener.htm)该接口用于接收调整事件。 |
| 9 | [容器监听器](/awt/awt_container_listener.htm)该接口用于接收容器事件。 |
| 10 | [鼠标移动监听器](/awt/awt_mousemotion_listener.htm)该接口用于接收鼠标移动事件。 |
| 11 | [焦点监听器](/awt/awt_focus_listener.htm)该接口用于接收焦点事件。 |