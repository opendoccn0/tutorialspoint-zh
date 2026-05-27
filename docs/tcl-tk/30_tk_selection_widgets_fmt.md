# Tk - 选择小部件

---

选择小部件用于在 Tk 应用程序中选择不同的选项。可用选择小部件的列表如下所示。

| 先生。 | 小部件和描述 |
| 1 | [单选按钮](/tcl-tk/tk_radio_button_widget.htm)具有一组开/关按钮和标签的小部件，可以选择其中一个。 |
| 2 | [检查按钮](/tcl-tk/tk_check_button_widget.htm)具有一组开/关按钮和标签的小部件，其中许多按钮和标签都可以选择。 |
| 3 | [菜单](/tcl-tk/tk_menu_widget.htm)充当菜单项支架的小部件。 |
| 4 | [列表框](/tcl-tk/tk_listbox_widget.htm)显示单元格列表的小部件，可以选择其中一个或多个单元格。 |

下面显示了一个使用选择小部件的简单 Tk 示例 -

```tcl
#!/usr/bin/wish

grid [frame .gender ]
grid [label .label1  -text "Male" -textvariable myLabel1 ] 
grid [radiobutton .gender.maleBtn -text "Male"   -variable gender -value "Male"
   -command "set  myLabel1 Male"] -row 1 -column 2
grid [radiobutton .gender.femaleBtn -text "Female" -variable gender -value "Female"
   -command "set  myLabel1 Female"] -row 1 -column 3
.gender.maleBtn select
grid [label .myLabel2  -text "Range 1 not selected" -textvariable myLabelValue2 ] 
grid [checkbutton .chk1 -text "Range 1" -variable occupied1 -command {if {$occupied1 } {
   set myLabelValue2 {Range 1 selected}
} else {
   set myLabelValue2 {Range 1 not selected}
} }]
proc setLabel {text} {
   .label configure -text $text 
}
```

当我们运行上面的程序时，我们将得到以下输出 -

![选择小部件示例](img/692fdf49fdb98b1e3a116763d45044c5.png)