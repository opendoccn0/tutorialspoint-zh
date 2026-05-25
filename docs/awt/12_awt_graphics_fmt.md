# AWT 图形类

图形控件允许应用程序在组件或图像上绘图。

## 图形控制

| 序号 | 控制与描述 |
| :--- | :--- |
| 1 | [`图形`](`/awt/awt_graphics_class.htm`)它是所有图形上下文的顶级抽象类。 |
| 2 | [`二维图形`](`/awt/awt_graphics2d_class.htm`)它是`Graphics`类的子类，提供对几何图形、坐标转换、颜色管理和文本布局的更复杂的控制。 |
| 3 | [`Arc2D`](`/awt/awt_arc2d_class.htm`)`Arc2D`是所有存储由框架矩形、起始角度、角度范围（弧长）和闭合类型（`OPEN`、`CHORD`或`PIE`）定义的2D弧的对象的抽象超类。 |
| 4 | [`二维三次曲线`](`/awt/awt_cubiccurve2d_class.htm`)`CubicCurve2D`类是存储二维三次曲线段的所有对象的抽象超类，它定义(x,y)坐标空间中的三次参数曲线段。 |
| 5 | [`二维椭圆`](`/awt/awt_ellipse2d_class.htm`)`Ellipse2D`是所有存储2D椭圆的对象的抽象超类，它描述了由框架矩形定义的椭圆。 |
| 6 | [`二维矩形`](`/awt/awt_rectangle2d_class.htm`)`Rectangle2D`类是所有存储2D矩形的对象的抽象超类，它描述由位置(x,y)和尺寸(wxh)定义的矩形。 |
| 7 | [`四线二维`](`/awt/awt_quadcurve2d_class.htm`)`QuadCurve2D`类是所有存储二维二次曲线段的对象的抽象超类，它描述(x,y)坐标空间中的二次参数曲线段。 |
| 8 | [`线二维`](`/awt/awt_line2d_class.htm`)此`Line2D`表示(x,y)坐标空间中的线段。 |
| 9 | [`字体`](`/awt/awt_font.htm`)`Font`类表示字体，用于以可见的方式呈现文本。 |
| 10 | [`颜色`](`/awt/awt_color.htm`)`Color`类用于封装默认sRGB颜色空间中的颜色或由`ColorSpace`标识的任意颜色空间中的颜色。 |
| 11 | [`基本笔画`](`/awt/awt_basicstroke.htm`)`BasicStroke`类为图形基元的轮廓定义一组基本的渲染属性，这些属性由`Graphics2D`对象渲染，该对象的`Stroke`属性设置为此`BasicStroke`。 |