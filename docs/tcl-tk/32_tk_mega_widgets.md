# Tk - 大型小部件

* * *

大型小部件包括许多复杂的小部件，这些小部件在一些大型 Tk 应用程序中经常需要。可用的大型小部件列表如下所示 -

| 先生。 | 小部件和描述 |
| 1 | [对话](/tcl-tk/tk_dialog_widget.htm)用于显示对话框的小部件。 |
| 2 | [纺纱箱](/tcl-tk/tk_spinbox_widget.htm)允许用户选择数字的小部件。 |
| 3 | [组合框](/tcl-tk/tk_combobox_widget.htm)将条目与可供使用的选项列表相结合的小部件。 |
| 4 | [笔记本](/tcl-tk/tk_notebook_widget.htm)选项卡式小部件有助于使用索引选项卡在多个页面之一之间进行切换。 |
| 5 | [进度条](/tcl-tk/tk_progressbar_widget.htm)用于为文件上传等长时间操作的进度提供视觉反馈的小部件。 |
| 6 | [树视图](/tcl-tk/tk_treeview_widget.htm)用于显示并允许浏览更多以树形式的项目层次结构的小部件。 |
| 7 | [滚动条](/tcl-tk/tk_scrollbar_widget.htm)没有文本或画布小部件的滚动小部件。 |
| 8 | [规模](/tcl-tk/tk_scale_widget.htm)缩放小部件以通过滑块选择数值。 |

下面显示了一个使用一些大型小部件的简单 Tk 示例。

```
#!/usr/bin/wish

ttk::treeview .tree -columns "Creator Year" -displaycolumns "Year Creator" 
.tree heading Creator -text "Creator" -anchor center
.tree heading Year -text "Year" -anchor center
pack .tree
.tree insert {} end -id Languages -text "Languages"
.tree insert Languages end -text C -values [list "Dennis Ritchie" "1990"]
proc scaleMe {mywidget scaleValue} {
   $mywidget configure -length $scaleValue
} 
pack [scale .s2  -from 100.0 -to 200.0 -length 100 -background yellow -borderwidth 5
   -font{Helvetica -18 bold} -foreground red -width 40 -relief ridge -orien horizontal
   -variable a -command "scaleMe .s2" ]
pack [ttk::progressbar .p1 -orient horizontal -length 200 -mode indeterminate -value 90]
pack [ttk::progressbar .p2 -orient horizontal -length 200 -mode determinate -variable a
   -maximum 75 -value 20]

```

当我们运行上面的程序时，我们将得到以下输出 -

![大型小部件示例](img/1d556bc897318c8ecad73616604cdb94.png)