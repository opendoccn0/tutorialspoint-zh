# AWT 事件类

Event 类代表事件。Java 为我们提供了各种事件类，但我们将讨论那些更常用的事件类。

## 事件对象类

它是所有事件状态对象派生的根类。所有事件都是通过对对象（`源`）的引用来构造的，该对象在逻辑上被认为是相关事件最初发生的对象。此类在 `java.util` 包中定义。

## 类声明

以下是 `java.util.EventObject` 类的声明：

```
public class EventObject
   extends Object
      implements Serializable
```

## 场地

以下是 `java.util.EventObject` 类的字段：

*   `protected Object source`——事件最初发生的对象。

## 类构造函数

| 序列号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `EventObject(Object source)` 构造一个原型事件。 |

## 类方法

| 序列号 | 方法及说明 |
| :--- | :--- |
| 1 | `Object getSource()` 最初发生事件的对象。 |
| 2 | `String toString()` 返回此 `EventObject` 的字符串表示形式。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.Object`

## AWT 事件类

以下是常用事件类的列表。

| 先生。没有。 | 控制与描述 |
| :--- | :--- |
| 1 | [AWT事件](/awt/awt_awt_event.htm) 它是所有 AWT 事件的根事件类。该类及其子类取代了原始的 `java.awt.Event` 类。 |
| 2 | [动作事件](/awt/awt_action_event.htm) 单击按钮或双击列表项时会生成 `ActionEvent`。 |
| 3 | [输入事件](/awt/awt_input_event.htm) `InputEvent` 类是所有组件级输入事件的根事件类。 |
| 4 | [关键事件](/awt/awt_key_event.htm) 输入字符时会生成按键事件。 |
| 5 | [鼠标事件](/awt/awt_mouse_event.htm) 该事件表示组件中发生了鼠标操作。 |
| 6 | [文本事件](/awt/awt_text_event.htm) 该类的对象代表文本事件。 |
| 7 | [窗口事件](/awt/awt_window_event.htm) 此类的对象表示窗口状态的变化。 |
| 8 | [调整事件](/awt/awt_adjustment_event.htm) 该类的对象表示由 `Adjustable` 对象发出的调整事件。 |
| 9 | [组件事件](/awt/awt_component_event.htm) 此类的对象表示窗口状态的变化。 |
| 10 | [容器事件](/awt/awt_container_event.htm) 此类的对象表示窗口状态的变化。 |
| 11 | [鼠标移动事件](/awt/awt_mousemotion_event.htm) 此类的对象表示窗口状态的变化。 |
| 12 | [绘制事件](/awt/awt_paint_event.htm) 此类的对象表示窗口状态的变化。 |