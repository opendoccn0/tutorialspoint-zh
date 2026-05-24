# Tk - 基本小部件

* * *

基本小部件是几乎所有 Tk 应用程序中都可用的常见小部件。下面给出了可用的基本小部件的列表 -

| 先生。 | 小部件和描述 |
| 1 | [标签](/tcl-tk/tk_label_widget.htm)用于显示单行文本的小部件。 |
| 2 | [按钮](/tcl-tk/tk_button_widget.htm)可点击并触发操作的小部件。 |
| 3 | [入口](/tcl-tk/tk_entry_widget.htm)用于接受单行文本作为输入的小部件。 |
| 4 | [信息](/tcl-tk/tk_message_widget.htm)用于显示多行文本的小部件。 |
| 5 | [文本](/tcl-tk/tk_text_widget.htm)用于显示和选择性编辑多行文本的小部件。 |
| 6 | [顶层](/tcl-tk/tk_toplevel_widget.htm)用于创建一个框架的小部件，该框架是一个新的顶级窗口。 |

下面显示了一个使用基本小部件的简单 Tk 示例 -

```
#!/usr/bin/wish

grid [label .myLabel -text "Label Widget" -textvariable labelText] 
grid [text .myText -width 20 -height 5]
.myText insert 1.0 "Text\nWidget\n"
grid [entry .myEntry -text "Entry Widget"]
grid [message .myMessage -background red -foreground white -text "Message\nWidget"]
grid [button .myButton1  -text "Button" -command "set labelText clicked"]

```

当我们运行上面的程序时，我们将得到以下输出 -

![基本小部件示例](img/003bba35e7f2dd1e633a911899be77e2.png)