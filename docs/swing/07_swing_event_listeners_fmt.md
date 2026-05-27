# SWING - 事件监听器

事件监听器代表负责处理事件的接口。Java 提供了各种事件监听器类，但是，我们只讨论那些更常用的事件监听器类。事件侦听器方法的每个方法都有一个作为对象的参数，该对象是`EventObject`类的子类。例如，鼠标事件侦听器方法将接受`MouseEvent`的实例，其中`MouseEvent`派生自`EventObject`。

## 事件监听器接口

它是每个侦听器接口都必须扩展的标记接口。该类定义在`java.util`包中。

## 类别声明

以下是`java.util.EventListener`接口的声明-

```
public interface EventListener

```

## SWING 事件监听器接口

以下是常用事件侦听器的列表。

| 先生。 | 类别和描述 |
| --- | --- |
| 1 | [动作监听器](/swing/swing_action_listener.htm)该接口用于接收动作事件。 |
| 2 | [组件监听器](/swing/swing_component_listener.htm)该接口用于接收组件事件。 |
| 3 | [项目监听器](/swing/swing_item_listener.htm)该接口用于接收item事件。 |
| 4 | [按键监听器](/swing/swing_key_listener.htm)该接口用于接收按键事件。 |
| 5 | [鼠标监听器](/swing/swing_mouse_listener.htm)该接口用于接收鼠标事件。 |
| 6 | [窗口监听器](/swing/swing_window_listener.htm)该接口用于接收窗口事件。 |
| 7 | [调整监听器](/swing/swing_adjustment_listener.htm)该接口用于接收调整事件。 |
| 8 | [容器监听器](/swing/swing_container_listener.htm)该接口用于接收容器事件。 |
| 9 | [鼠标移动监听器](/swing/swing_mousemotion_listener.htm)该接口用于接收鼠标移动事件。 |
| 10 | [焦点监听器](/swing/swing_focus_listener.htm)该接口用于接收焦点事件。 |