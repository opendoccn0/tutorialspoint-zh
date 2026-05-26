# Euphoria - 图书馆日常事务

提供了大量的库例程。有些直接内置于解释器中，例如`ex.exe`、`exw.exe`或`exu`。其他是用 Euphoria 编写的，您必须将 `.e` 文件之一包含在`euphoria\include`目录中才能使用它们。

为了指示可以传入和返回什么类型的对象，使用以下前缀 -

| 序列号 | 前缀和描述 |
| --- | --- |
| 1 | **X**一般对象（Atomics或序列） |
| 2 | **s**一个序列 |
| 3 | **A**一个Atomics |
| 4 | **我**一个整数 |
| 5 | **号**用作文件编号的整数 |
| 6 | **英石**字符串序列或单字符Atomics |

## 预定义类型

除了使用这些类型声明变量之外，您还可以像普通函数一样调用它们，以测试值是否为某种类型。

| `integer()` | - | 测试对象是否是整数 |
| `atom()` | - | 测试一个物体是否是Atomics |
| `sequence()` | - | 测试一个对象是否是一个序列 |
| `object()` | - | 测试一个对象是否是一个对象（始终为真） |

## 序列操作

| `length()` | - | 返回序列的长度 |
| `repeat()` | - | 重复一个对象n次以形成长度为n的序列 |
| `reverse()` | - | 反转序列 |
| `append()` | - | 将新元素添加到序列末尾 |
| `prepend()` | - | 将新元素添加到序列的开头 |

## 搜索和排序

| `compare()` | - | 比较两个对象 |
| `equal()` | - | 测试两个对象是否相同 |
| `find()` | - | 在序列中查找对象 - 从元素编号 1 开始搜索 |
| `find_from()` | - | 查找序列中的对象 - 从任意元素编号开始搜索 |
| `match()` | - | 查找一个序列作为另一个序列的切片 - 从元素号 1 开始搜索 |
| `match_from()` | - | 查找一个序列作为另一个序列的切片 - 从任意元素编号开始搜索 |
| `sort()` | - | 将序列的元素按升序排序 |
| `custom_sort()` | - | 根据您提供的比较函数对序列的元素进行排序 |

## 模式匹配

| `lower()` | - | 将Atomics或序列转换为小写 |
| `upper()` | - | 将Atomics或序列转换为大写 |
| `wildcard_match()` | - | 包含 `?` 和 `*` 通配符的模式匹配 |
| `wildcard_file()` | - | 将文件名与通配符规范进行匹配 |

## 数学

这些例程可以应用于单个Atomics或值序列。

| `sqrt()` | - | 计算对象的平方根 |
| `rand()` | - | 生成随机数 |
| `sin()` | - | 计算角度的正弦 |
| `arcsin()` | - | 计算给定正弦的角度 |
| `cos()` | - | 计算角度的余弦 |
| `arccos()` | - | 计算给定余弦的角度 |
| `tan()` | - | 计算角度的正切 |
| `arctan()` | - | 计算数字的反正切 |
| `log()` | - | 计算自然对数 |
| `floor()` | - | 向下舍入到最接近的整数 |
| `remainder()` | - | 计算一个数字除以另一个数字时的余数 |
| `power()` | - | 计算一个数的幂 |
| `PI` | - | 数学值 PI (3.14159...) |

## 按位逻辑运算

这些例程将数字视为二进制位的集合，并对数字的二进制表示中的相应位执行逻辑运算。

没有用于左移或右移位的例程，但您可以通过乘以或除以 2 的幂来实现相同的效果。

| `and_bits()` | - | 对相应位进行逻辑与 |
| `or_bits()` | - | 对相应位执行逻辑或 |
| `xor_bits()` | - | 对相应位进行逻辑异或 |
| `not_bits()` | - | 对所有位执行逻辑 NOT |

## 文件和设备 I/O

要在文件或设备上进行输入或输出，您必须首先打开文件或设备，然后使用下面的例程对其进行读取或写入，最后关闭文件或设备。`open()`将为您提供一个文件号，用作其他 I/O 例程的第一个参数。某些文件/设备会自动为您打开（作为文本文件） -

*   0 - 标准输入
*   1 - 标准输出
*   2 - 标准误差

| `open()` | - | 打开文件或设备 |
| `close()` | - | 关闭文件或设备 |
| `flush()` | - | 将缓冲数据刷新到文件或设备 |
| `lock_file()` | - | 锁定文件或设备 |
| `unlock_file()` | - | 解锁文件或设备 |
| `print()` | - | 在一行上打印一个 Euphoria 对象，用大括号和逗号 {,,} 显示结构 |
| `pretty_print()` | - | 使用多行和适当的缩进以良好可读的形式打印 Euphoria 对象 |
| `?` | - | `print(1, x)` 的简写 |
| `sprint()` | - | 以字符串序列形式返回打印的 Euphoria 对象 |
| `printf()` | - | 格式化打印到文件或设备 |
| `sprintf()` | - | 以字符串序列形式返回的格式化打印 |
| `puts()` | - | 将字符串序列输出到文件或设备 |
| `getc()` | - | 从文件或设备读取下一个字符 |
| `gets()` | - | 从文件或设备读取下一行 |
| `get_bytes()` | - | 从文件或设备中读取接下来的 n 个字节 |
| `prompt_string()` | - | 提示用户输入字符串 |
| `get_key()` | - | 检查用户按下的键，不要等待 |
| `wait_key()` | - | 等待用户按键 |
| `get()` | - | 从文件中读取任何 Euphoria 对象的表示 |
| `prompt_number()` | - | 提示用户输入数字 |
| `value()` | - | 从字符串中读取任何 Euphoria 对象的表示 |
| `seek()` | - | 移动到打开文件中的任意字节位置 |
| `where()` | - | 报告打开文件中的当前字节位置 |
| `current_dir()` | - | 返回当前目录的名称 |
| `chdir()` | - | 更改为新的当前目录 |
| `dir()` | - | 返回目录中所有文件的完整信息 |
| `walk_dir()` | - | 递归遍历目录中的所有文件 |
| `allow_break()` | - | 是否允许 control-c/control-Break 终止你的程序 |
| `check_break()` | - | 检查用户是否按下了 control-c 或 control-Break |

## 鼠标支持（DOS32 和 Linux）

在 Windows XP 上，如果您希望 DOS 鼠标在（非全屏）窗口中工作，则必须在 DOS 窗口的属性中禁用快速编辑模式。

| `get_mouse()` | - | 返回鼠标“事件”（点击、移动） |
| `mouse_events()` | - | 选择要监视的鼠标事件 |
| `mouse_pointer()` | - | 显示或隐藏鼠标指针 |

## 操作系统

| `time()` | - | 自过去某个固定点以来的秒数 |
| `tick_rate()` | - | 设置每秒时钟滴答数 (DOS32) |
| `date()` | - | 当前的年、月、日、时、分、秒等。 |
| `command_line()` | - | 用于运行该程序的命令行 |
| `getenv()` | - | 获取环境变量的值 |
| `system()` | - | 执行操作系统命令行 |
| `system_exec()` | - | 执行程序并获取其退出代码 |
| `abort()` | - | 终止执行 |
| `sleep()` | - | 暂停执行一段时间 |
| `platform()` | - | 找出我们正在运行的操作系统 |

## 特殊机器相关例程

| `machine_func()` | - | 具有返回值的专门内部操作 |
| `machine_proc()` | - | 无返回值的专门内部操作 |

## 调试

| `trace()` | - | 动态打开或关闭跟踪 |
| `profile()` | - | 动态打开或关闭分析 |

## 图形和声音

以下例程可让您在屏幕上显示信息。在 DOS 中，PC 屏幕可以置于多种图形模式之一。

### 以下例程适用于所有文本和像素图形模式

| [`清屏`](http://www.rapideuphoria.com/lib_c_d.htm#clear_screen) | - | 清除屏幕 |
| [`位置`](http://www.rapideuphoria.com/lib_p_r.htm#position) | - | 设置光标所在行和列 |
| [`获取位置`](http://www.rapideuphoria.com/lib_e_g.htm#get_position) | - | 返回光标所在行和列 |
| [`图形模式`](http://www.rapideuphoria.com/lib_e_g.htm#graphics_mode) | - | 选择新的像素图形或文本模式（`DOS32`） |
| [`视频配置`](http://www.rapideuphoria.com/lib_u_z.htm#video_config) | - | 返回当前模式的参数 |
| [`滚动`](http://www.rapideuphoria.com/lib_s_t.htm#scroll) | - | 向上或向下滚动文本 |
| [`裹`](http://www.rapideuphoria.com/lib_u_z.htm#wrap) | - | 控制线在屏幕右边缘换行 |
| [`文字颜色`](http://www.rapideuphoria.com/lib_s_t.htm#text_color) | - | 设置前景文本颜色 |
| [`背景颜色`](http://www.rapideuphoria.com/lib_a_b.htm#bk_color) | - | 设置背景颜色 |
| [`调色板`](http://www.rapideuphoria.com/lib_p_r.htm#palette) | - | 更改一种颜色编号的颜色 (`DOS32`) |
| [`所有调色板`](http://www.rapideuphoria.com/lib_a_b.htm#all_palette) | - | 更改所有颜色编号的颜色 (`DOS32`) |
| [`获取所有调色板`](http://www.rapideuphoria.com/lib_e_g.htm#get_all_palette) | - | 获取所有颜色的调色板值（`DOS32`） |
| [`读取位图`](http://www.rapideuphoria.com/lib_p_r.htm#read_bitmap) | - | 读取位图 (`.bmp`) 文件并返回调色板和二维像素序列 |
| [`保存位图`](http://www.rapideuphoria.com/lib_s_t.htm#save_bitmap) | - | 创建一个位图 (`.bmp`) 文件，给定调色板和二维像素序列 |
| [`获取活动页面`](http://www.rapideuphoria.com/lib_e_g.htm#get_active_page) | - | 返回当前正在写入的页面（`DOS32`） |
| [`设置活动页面`](http://www.rapideuphoria.com/lib_s_t.htm#set_active_page) | - | 更改当前正在写入的页面（`DOS32`） |
| [`获取显示页面`](http://www.rapideuphoria.com/lib_e_g.htm#get_display_page) | - | 返回当前显示的页面（`DOS32`） |
| [`设置显示页面`](http://www.rapideuphoria.com/lib_s_t.htm#set_display_page) | - | 更改当前显示的页面 (`DOS32`) |
| [`声音`](http://www.rapideuphoria.com/lib_s_t.htm#sound) | - | 在 PC 扬声器上发出声音 (`DOS32`) |

### 以下例程仅在文本模式下工作

| [`光标`](http://www.rapideuphoria.com/lib_c_d.htm#cursor) | - | 选择光标形状 |
| [`文本行数`](http://www.rapideuphoria.com/lib_s_t.htm#text_rows) | - | 设置文本屏幕上的行数 |
| [`获取屏幕字符`](http://www.rapideuphoria.com/lib_e_g.htm#get_screen_char) | - | 从屏幕上获取一个字符 |
| [`put_screen_char`](http://www.rapideuphoria.com/lib_p_r.htm#put_screen_char) | - | 在屏幕上放置一个或多个字符 |
| [`保存文本图像`](http://www.rapideuphoria.com/lib_s_t.htm#save_text_image) | - | 从文本屏幕保存矩形区域 |
| [`显示文本图像`](http://www.rapideuphoria.com/lib_c_d.htm#display_text_image) | - | 在文本屏幕上显示图像 |

### 以下例程仅在像素图形模式下工作（`DOS32`）

| [`像素`](http://www.rapideuphoria.com/lib_p_r.htm#pixel) | - | 设置一个像素或一组像素的颜色 |
| [`获取像素`](http://www.rapideuphoria.com/lib_e_g.htm#get_pixel) | - | 读取一个像素或一组像素的颜色 |
| [`画线`](http://www.rapideuphoria.com/lib_c_d.htm#draw_line) | - | 用直线连接一系列图形点 |
| [`多边形`](http://www.rapideuphoria.com/lib_p_r.htm#polygon) | - | 画一个n边图形 |
| [`椭圆`](http://www.rapideuphoria.com/lib_e_g.htm#ellipse) | - | 画一个椭圆或圆 |
| [`保存屏幕`](http://www.rapideuphoria.com/lib_s_t.htm#save_screen) | - | 将屏幕保存为位图 (`.bmp`) 文件 |
| [`保存图片`](http://www.rapideuphoria.com/lib_s_t.htm#save_image) | - | 从像素图形屏幕保存矩形区域 |
| [`显示图像`](http://www.rapideuphoria.com/lib_c_d.htm#display_image) | - | 在像素图形屏幕上显示图像 |

## 多任务处理

以下例程可让您在屏幕上显示信息。在 DOS 中，PC 屏幕可以置于多种图形模式之一。

### 以下例程适用于所有文本和像素图形模式

| [`任务时钟开始`](http://www.rapideuphoria.com/lib_s_t.htm#task_clock_start) | - | 重新启动调度程序的时钟 |
| [`任务时钟停止`](http://www.rapideuphoria.com/lib_s_t.htm#task_clock_stop) | - | 停止调度程序的时钟 |
| [`任务创建`](http://www.rapideuphoria.com/lib_s_t.htm#task_create) | - | 创建一个新任务 |
| [`任务列表`](http://www.rapideuphoria.com/lib_s_t.htm#task_list) | - | 获取所有任务的列表 |
| [`任务计划`](http://www.rapideuphoria.com/lib_s_t.htm#task_schedule) | - | 安排任务执行 |
| [`任务自身`](http://www.rapideuphoria.com/lib_s_t.htm#task_self) | - | 返回当前任务的任务id |
| [`任务状态`](http://www.rapideuphoria.com/lib_s_t.htm#task_status) | - | 任务的当前状态（活动、暂停、终止） |
| [`任务挂起`](http://www.rapideuphoria.com/lib_s_t.htm#task_suspend) | - | 暂停任务。 |
| [`任务产量`](http://www.rapideuphoria.com/lib_s_t.htm#task_yield) | - | 产量控制，以便调度程序可以选择要运行的新任务。 |