# PyGTK - 视口类

## 视口类概述

如果某个小部件的面积大于顶层窗口的面积，则它与 `ViewPort` 容器关联。`gtk.Viewport` 小部件提供了在 `ScrolledWindow` 中使用的调整功能。例如，标签小部件没有任何调整。因此它需要一个视口。某些小部件具有本机滚动支持。但是 `Label` 或 `gtk.Table` 小部件没有内置的滚动支持。因此他们必须使用视口。

`ViewPort` 类具有以下构造函数：

```
gtk.Viewport(hadj, vadj)
```

这里，`hadj` 和 `vadj` 是与视口关联的调整对象。

## Viewport类方法

`gtk.ViewPort` 类使用以下方法：

*   `Viewport.set_hadjustment()` - 设置“hadjustment”属性。
*   `Viewport.set_vadjustment()` - 设置“vadjustment”属性。
*   `Viewport.set_shadow_type()` - 这将“shadow-type”属性设置为 `type` 的值。`type` 的值必须是以下之一：
    *   `gtk.SHADOW_NONE`
    *   `gtk.SHADOW_IN`
    *   `gtk.SHADOW_OUT`
    *   `gtk.SHADOW_ETCHED_IN`
    *   `gtk.SHADOW_ETCHED_OUT`

当水平和垂直 `gtk.Adjustment` 对象之一或两者更改时，`gtk.Viewport` 对象会发出 `set-scroll-adjustment` 信号。