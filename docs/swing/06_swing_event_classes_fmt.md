# SWING - 活动类别

---

事件类代表事件。Java 提供了各种 `Event` 类，但是，仅讨论那些更常用的事件类。

## 事件对象类

它是所有事件状态对象派生的根类。所有事件都是通过对对象（源）的引用来构造的，**源**在逻辑上被认为是相关事件最初发生的对象。该类定义在 `java.util` 包中。

## 类别声明

以下是 `java.util.EventObject` 类的声明-

```java
public class EventObject
   extends Object
      implements Serializable

```

## 场地

以下是 `java.util.EventObject` 类的字段-

`protected Object source` - 事件最初发生的对象。

## 类构造函数

| 先生。 | 构造函数及描述 |
| --- | --- |
| 1 | `事件对象（对象源）` 构造一个原型事件。 |

## 类方法

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | `对象 getSource()` 最初发生事件的对象。 |
| 2 | `字符串转字符串()` 返回此 `EventObject` 的字符串表示形式。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.lang.Object`

## SWING 活动课程

以下是常用事件类的列表。

| 先生。 | 类别和描述 |
| --- | --- |
| 1 | [AWT事件](/swing/swing_awt_event.htm) 它是所有 SWING 事件的根事件类。该类及其子类取代了原始的 `java.awt.Event` 类。 |
| 2 | [动作事件](/swing/swing_action_event.htm) 单击按钮或双击列表项时会生成 `ActionEvent`。 |
| 3 | [输入事件](/swing/swing_input_event.htm) `InputEvent` 类是所有组件级输入事件的根事件类。 |
| 4 | [关键事件](/swing/swing_key_event.htm) 输入字符时会生成按键事件。 |
| 5 | [鼠标事件](/swing/swing_mouse_event.htm) 该事件表示组件中发生了鼠标操作。 |
| 6 | [窗口事件](/swing/swing_window_event.htm) 该类的对象表示窗口状态的变化。 |
| 7 | [调整事件](/swing/swing_adjustment_event.htm) 该类的对象表示由 `Adjustable` 对象发出的调整事件。 |
| 8 | [组件事件](/swing/swing_component_event.htm) 该类的对象表示窗口状态的变化。 |
| 9 | [容器事件](/swing/swing_container_event.htm) 该类的对象表示窗口状态的变化。 |
| 10 | [鼠标移动事件](/swing/swing_mousemotion_event.htm) 该类的对象表示窗口状态的变化。 |
| 11 | [绘制事件](/swing/swing_paint_event.htm) 该类的对象表示窗口状态的变化。 |