# Tk - 布局小部件

* * *

布局小部件用于处理 Tk 应用程序的布局。框架小部件用于对其他小部件进行分组，而放置、打包和网格是布局管理器，可让您完全控制向窗口的添加。可用布局小部件的列表如下所示 -

| 序号 | 小部件和描述 |
|------|-------------|
| 1 | [框架](/tcl-tk/tk_frame_widget.htm) 用于容纳其他小部件的容器小部件。 |
| 2 | [地方](/tcl-tk/tk_place_widget.htm) 用于将其他小部件保存在特定位置的小部件，并具有其原点坐标和精确大小。 |
| 3 | [盒](/tcl-tk/tk_pack_widget.htm) 简单的小部件，用于在将小部件放入父小部件之前将它们组织成块。 |
| 4 | [网格](/tcl-tk/tk_grid_widget.htm) 小部件以不同方向嵌套小部件。 |

下面显示了布局小部件的简单 Tk 示例 -

```tcl
#!/usr/bin/wish

frame .myFrame1 -background red  -relief ridge -borderwidth 8 -padx 10 -pady 10
   -height 100 -width 100
frame .myFrame2 -background blue  -relief ridge -borderwidth 8 -padx 10 -pady 10
   -height 100 -width 50
pack .myFrame1 
pack .myFrame2
```

当我们运行上面的程序时，我们将得到以下输出 -

![框架小部件示例](img/7ffb7d6ddab6451812109784b12f9954.png)