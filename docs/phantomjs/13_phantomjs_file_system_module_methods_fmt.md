# PhantomJS

## 文件系统模块方法

下表包含文件系统模块上可用的所有方法及其说明。

| 序列号 | 方法与说明 |
| :--- | :--- |
| 1 | [`绝对`](/phantomjs/phantomjs_absolute_method.htm) 该方法给出了 PhantomJS 运行的绝对路径。 |
| 2 | [`改变工作目录`](/phantomjs/phantomjs_changeworkingdirectory_method.htm) 这允许您更改工作目录并返回 true，如果成功则返回 false。 |
| 3 | [`复制树`](/phantomjs/phantomjs_copytree_method.htm) `copyTree` 会将目录从一个路径复制到另一个路径。第一个参数是源文件夹，第二个参数是目标文件夹。 |
| 4 | [`复制`](/phantomjs/phantomjs_copy_method.htm) 此方法有助于将文件从一个位置复制到另一个位置。它需要两个参数。第一个参数是源文件，第二个参数是要复制的文件路径。如果源文件或目标文件不存在，它将抛出错误。 |
| 5 | [`存在`](/phantomjs/phantomjs_exists_method.htm) 它检查系统中是否存在给定的文件路径。如果存在则返回 true，否则返回 false。 |
| 6 | [`是绝对的`](/phantomjs/phantomjs_isabsolute_method.htm) 如果文件路径是绝对路径，则此方法将返回 true；如果是相对路径，则此方法将返回 false。 |
| 7 | [`是目录`](/phantomjs/phantomjs_isdirectory_method.htm) `isDirectory` 告诉给定的文件是否是目录。如果是目录，则返回 true，否则返回 false。如果给定路径不存在，则返回 false。 |
| 8 | [`是可执行文件`](/phantomjs/phantomjs_isexecutable_method.htm) 此方法将判断给定文件是否可执行。如果可执行，则返回 true，否则返回 false。 |
| 9 | [`是文件`](/phantomjs/phantomjs_isfile_method.htm) 这给出了给定的文件路径是否是文件的详细信息。如果它是一个文件，则返回 true；如果不是，则返回 false。 |
| 10 | [`是链接`](/phantomjs/phantomjs_islink_method.htm) 如果文件路径是符号链接，则返回 true，否则返回 false。 |
| 11 | [`可读`](/phantomjs/phantomjs_isreadable_method.htm) 它检查给定文件是否可读。如果是，则给出 true；如果否，则给出 false。 |
| 12 | [`是可写的`](/phantomjs/phantomjs_iswritable_method.htm) 它告诉给定的文件是否可写。如果是则返回 true，否则返回 false。 |
| 13 | [`上一次更改`](/phantomjs/phantomjs_lastmodified_method.htm) 提供对文件进行的最后修改的详细信息。它告诉文件最后修改的日期和时间。 |
| 14 | [`列表`](/phantomjs/phantomjs_list_method.htm) 它给出了目录中存在的所有文件。 |
| 15 | [`建立目录`](/phantomjs/phantomjs_makedirectory_method.htm) 创建一个新目录。 |
| 16 | [`生成树`](/phantomjs/phantomjs_maketree_method.htm) `makeTree` 创建所有必要的文件夹以便能够形成最终目录。如果创建成功，则返回 true，否则返回 false。如果目录已经存在，则返回true。 |
| 17 | [`移动`](/phantomjs/phantomjs_move_method.htm) 它将把文件从一个路径移动到另一路径。 |
| 18 | [`打开`](/phantomjs/phantomjs_open_file_system_method.htm) 它用于打开文件。 |
| 19 | [`读链接`](/phantomjs/phantomjs_readlink_method.htm) 这将返回符号链接（或 Windows 上的快捷方式）指向的文件或文件夹的绝对路径。如果路径不是符号链接或快捷方式，它将返回空字符串。 |
| 20 | [`读`](/phantomjs/phantomjs_read_method.htm) 这将读取给定的文件。 |
| 21 | [`删除目录`](/phantomjs/phantomjs_removedirectory_method.htm) 这将删除给定的目录。 |
| 22 | [`删除树`](/phantomjs/phantomjs_removetree_method.htm) 它将删除给定文件夹中的所有文件和文件夹，最后删除文件夹本身。如果执行此过程时出现任何错误，它将抛出错误 -“无法删除目录树 PATH”并挂起执行。 |
| 23 | [`消除`](/phantomjs/phantomjs_remove_method.htm) 它删除给定的文件。 |
| 24 | [`尺寸`](/phantomjs/phantomjs_size_method.htm) 它给出了文件的大小。 |
| 25 | [`触碰`](/phantomjs/phantomjs_touch_method.htm) 它创建一个给定的文件。 |
| 26 | [`写`](/phantomjs/phantomjs_write_method.htm) 写入给定文件。 |