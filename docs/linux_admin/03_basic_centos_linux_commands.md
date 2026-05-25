# Linux 管理员 - 基本 CentOS Linux 命令

* * *

在学习 CentOS Linux 管理员的工具之前，了解 Linux 管理命令行背后的原理非常重要。

Linux 的设计基于 Unix 哲学：“将小型、精确的工具链接在一起，简化更大的任务”。从根本上来说，Linux 在很多时候并没有针对某一特定用途的大型单一用途应用程序。相反，有数百种基本实用程序组合在一起可以提供强大的功能来高效地完成大型任务。

## Linux 哲学的例子

例如，如果管理员想要系统上所有当前用户的列表，则可以使用以下链接命令来获取所有系统用户的列表。执行该命令时，系统上的用户按字母顺序列出。

```
[root@centosLocal centos]# cut /etc/passwd -d":" -f1 | sort 
abrt 
adm 
avahi 
bin 
centos 
chrony 
colord 
daemon 
dbus

```

使用以下命令可以轻松将此列表导出到文本文件中。

```
[root@localhost /]# cut /etc/passwd -d ":" -f1 > system_users.txt        
[root@localhost /]# cat ./system_users.txt | sort | wc –l 
40       
[root@localhost /]#

```

还可以将用户列表与稍后的导出进行比较。

```
[root@centosLocal centos]#  cut /etc/passwd -d ":" -f1 > system_users002.txt && 
   cat system_users002.txt | sort | wc -l 
41 
[root@centosLocal centos]# diff ./system_users.txt ./system_users002.txt  
evilBackdoor [root@centosLocal centos]#

```

系统中添加了一个新用户“evilBackdoor”。

通过这种链接小工具来完成更大任务的方法，使脚本执行这些命令比定期通过电子邮件发送结果更简单。

每个 Linux 管理员都应该精通的基本命令是 -

*   [维姆](/linux_admin/linux_admin_using_vi_vim_text_editor.htm)
*   [grep](/linux_admin/linux_admin_grep_command.htm)
*   [多多少少](/linux_admin/linux_admin_more_and_less_command.htm)
*   [尾巴](/linux_admin/linux_admin_tail_command.htm)
*   [头](/linux_admin/linux_admin_head_command.htm)
*   [厕所](/linux_admin/linux_admin_wc_command.htm)
*   [种类](/linux_admin/linux_admin_sort_command.htm)
*   [独特的](/linux_admin/linux_admin_uniq_command.htm)
*   [球座](/linux_admin/linux_admin_tee_command.htm)
*   [猫](/linux_admin/linux_admin_cat_command.htm)
*   [切](/linux_admin/linux_admin_cut_command.htm)
*   [sed](/linux_admin/linux_admin_sed_command.htm)
*   [t](/linux_admin/linux_admin_tr_command.htm)
*   [粘贴](/linux_admin/linux_admin_paste_command.htm)

在 Linux 世界中，管理员每天都使用**过滤命令来解析日志、过滤命令输出以及使用交互式 shell 脚本执行操作。**如前所述，这些命令的强大之处在于它们能够通过称为**管道的**过程相互修改。

以下命令显示 CentOS 主用户词典中有多少个以字母 a 开头的单词。

```
[root@centosLocal ~]# egrep '^a.*$' /usr/share/dict/words | wc -l 
25192 
[root@centosLocal ~]#

```