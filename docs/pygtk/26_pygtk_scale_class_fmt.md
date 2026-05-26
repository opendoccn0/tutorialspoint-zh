# PyGTK - 规模类

此类充当 `HScale` 和 `VScale` 小部件的抽象基类。这些小部件用作滑块控件并选择数值。

该抽象类的以下方法由 `HScale` 类和 `VScale` 类实现 -

*   `set_digits()` - 设置用于显示小部件瞬时值的小数位数。
*   `set_draw_value()` - 设置为 `True`，当前值将显示在滑块旁边。
*   `set_value_pos()` - 这是绘制值的位置。这可以是 `gtk.POS_LEFT`、`gtk.POS_RIGHT`、`gtk.POS_TOP` 或 `gtk.POS_BOTTOM`。

`gtk.HScale` 类的对象提供水平滑块，而 `gtk.VScale` 类的对象提供垂直滑块。这两个类都有相同的构造函数 -

```
gtk.HScale(Adjustment = None)
gtk.VScale(Adjustment = None)
```

调整对象包含许多提供对值和界限的访问的属性。