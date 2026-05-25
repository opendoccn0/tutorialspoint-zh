# Euphoria - 图书馆日常事务

* * *

提供了大量的库例程。有些直接内置于解释器中，例如**ex.exe、exw.exe 或 exu**。其他是用 Euphoria 编写的，您必须将 .e 文件之一包含在**euphoria\include**目录中才能使用它们。

为了指示可以传入和返回什么类型的对象，使用以下前缀 -

| 序列号 | 前缀和描述 |
| 1 | **X**一般对象（Atomics或序列） |
| 2 | **s**一个序列 |
| 3 | **A**一个Atomics |
| 4 | **我**一个整数 |
| 5 | **号**用作文件编号的整数 |
| 6 | **英石**字符串序列或单字符Atomics |

## 预定义类型

除了使用这些类型声明变量之外，您还可以像普通函数一样调用它们，以测试值是否为某种类型。

| [整数](http://www.rapideuphoria.com/lib_h_o.htm#integer) | - | 测试对象是否是整数 |
| [Atomics](http://www.rapideuphoria.com/lib_a_b.htm#atom) | - | 测试一个物体是否是Atomics |
| [顺序](http://www.rapideuphoria.com/lib_s_t.htm#sequence) | - | 测试一个对象是否是一个序列 |
| [目的](http://www.rapideuphoria.com/lib_h_o.htm#object) | - | 测试一个对象是否是一个对象（始终为真） |

## 序列操作

| [长度](http://www.rapideuphoria.com/lib_h_o.htm#length) | - | 返回序列的长度 |
| [重复](http://www.rapideuphoria.com/lib_p_r.htm#repeat) | - | 重复一个对象n次以形成长度为n的序列 |
| [撤销](http://www.rapideuphoria.com/lib_p_r.htm#reverse) | - | 反转序列 |
| [附加](http://www.rapideuphoria.com/lib_a_b.htm#append) | - | 将新元素添加到序列末尾 |
| [前置](http://www.rapideuphoria.com/lib_p_r.htm#prepend) | - | 将新元素添加到序列的开头 |

## 搜索和排序

| [比较](http://www.rapideuphoria.com/lib_c_d.htm#compare) | - | 比较两个对象 |
| [平等的](http://www.rapideuphoria.com/lib_e_g.htm#equal) | - | 测试两个对象是否相同 |
| [寻找](http://www.rapideuphoria.com/lib_e_g.htm#find) | - | 在序列中查找对象 - 从元素编号 1 开始搜索 |
| [查找来源](http://www.rapideuphoria.com/lib_e_g.htm#find_from) | - | 查找序列中的对象 - 从任意元素编号开始搜索 |
| [匹配](http://www.rapideuphoria.com/lib_h_o.htm#match) | - | 查找一个序列作为另一个序列的切片 - 从元素号 1 开始搜索 |
| [匹配来源](http://www.rapideuphoria.com/lib_h_o.htm#match_from) | - | 查找一个序列作为另一个序列的切片 - 从任意元素编号开始搜索 |
| [种类](http://www.rapideuphoria.com/lib_s_t.htm#sort) | - | 将序列的元素按升序排序 |
| [自定义排序](http://www.rapideuphoria.com/lib_c_d.htm#custom_sort) | - | 根据您提供的比较函数对序列的元素进行排序 |

## 模式匹配

| [降低](http://www.rapideuphoria.com/lib_h_o.htm#lower) | - | 将Atomics或序列转换为小写 |
| [上](http://www.rapideuphoria.com/lib_u_z.htm#upper) | - | 将Atomics或序列转换为大写 |
| [通配符匹配](http://www.rapideuphoria.com/lib_u_z.htm#wildcard_match) | - | 匹配包含 ? 的模式 和 * 通配符 |
| [通配符文件](http://www.rapideuphoria.com/lib_u_z.htm#wildcard_file) | - | 将文件名与通配符规范进行匹配 |

## 数学

这些例程可以应用于单个Atomics或值序列。

| [开方](http://www.rapideuphoria.com/lib_s_t.htm#sqrt) | - | 计算对象的平方根 |
| [兰特](http://www.rapideuphoria.com/lib_p_r.htm#rand) | - | 生成随机数 |
| [罪](http://www.rapideuphoria.com/lib_s_t.htm#sin) | - | 计算角度的正弦 |
| [反正弦](http://www.rapideuphoria.com/lib_a_b.htm#arcsin) | - | 计算给定正弦的角度 |
| [因斯](http://www.rapideuphoria.com/lib_c_d.htm#cos) | - | 计算角度的余弦 |
| [阿科斯](http://www.rapideuphoria.com/lib_a_b.htm#arccos) | - | 计算给定余弦的角度 |
| [晒黑](http://www.rapideuphoria.com/lib_s_t.htm#tan) | - | 计算角度的正切 |
| [反正切](http://www.rapideuphoria.com/lib_a_b.htm#arctan) | - | 计算数字的反正切 |
| [日志](http://www.rapideuphoria.com/lib_h_o.htm#log) | - | 计算自然对数 |
| [地面](http://www.rapideuphoria.com/lib_e_g.htm#floor) | - | 向下舍入到最接近的整数 |
| [余](http://www.rapideuphoria.com/lib_p_r.htm#remainder) | - | 计算一个数字除以另一个数字时的余数 |
| [力量](http://www.rapideuphoria.com/lib_p_r.htm#power) | - | 计算一个数的幂 |
| [PI](http://www.rapideuphoria.com/lib_p_r.htm#PI) | - | 数学值 PI (3.14159...) |

## 按位逻辑运算

这些例程将数字视为二进制位的集合，并对数字的二进制表示中的相应位执行逻辑运算。

没有用于左移或右移位的例程，但您可以通过乘以或除以 2 的幂来实现相同的效果。

| [和位](http://www.rapideuphoria.com/lib_a_b.htm#and_bits) | - | 对相应位进行逻辑与 |
| [或位](http://www.rapideuphoria.com/lib_h_o.htm#or_bits) | - | 对相应位执行逻辑或 |
| [异或位](http://www.rapideuphoria.com/lib_u_z.htm#xor_bits) | - | 对相应位进行逻辑异或 |
| [不_位](http://www.rapideuphoria.com/lib_h_o.htm#not_bits) | - | 对所有位执行逻辑 NOT |

## 文件和设备 I/O

要在文件或设备上进行输入或输出，您必须首先打开文件或设备，然后使用下面的例程对其进行读取或写入，最后关闭文件或设备。[open()](http://www.rapideuphoria.com/lib_h_o.htm#open)将为您提供一个文件号，用作其他 I/O 例程的第一个参数。某些文件/设备会自动为您打开（作为文本文件） -

*   0 - 标准输入
*   1 - 标准输出
*   2 - 标准误差

| [打开](http://www.rapideuphoria.com/lib_h_o.htm#open) | - | 打开文件或设备 |
| [关闭](http://www.rapideuphoria.com/lib_c_d.htm#close) | - | 关闭文件或设备 |
| [冲水](http://www.rapideuphoria.com/lib_e_g.htm#flush) | - | 将缓冲数据刷新到文件或设备 |
| [锁文件](http://www.rapideuphoria.com/lib_h_o.htm#lock_file) | - | 锁定文件或设备 |
| [解锁文件](http://www.rapideuphoria.com/lib_u_z.htm#unlock_file) | - | 解锁文件或设备 |
| [打印](http://www.rapideuphoria.com/lib_p_r.htm#print) | - | 在一行上打印一个 Euphoria 对象，用大括号和逗号 {,,} 显示结构 |
| [漂亮的打印](http://www.rapideuphoria.com/lib_p_r.htm#pretty_print) | - | 使用多行和适当的缩进以良好可读的形式打印 Euphoria 对象 |
| [？X](http://www.rapideuphoria.com/lib_a_b.htm#?) | - | print(1, x) 的简写 |
| [短跑](http://www.rapideuphoria.com/lib_s_t.htm#sprint) | - | 以字符串序列形式返回打印的 Euphoria 对象 |
| [打印函数](http://www.rapideuphoria.com/lib_p_r.htm#printf) | - | 格式化打印到文件或设备 |
| [冲刺函数](http://www.rapideuphoria.com/lib_s_t.htm#sprintf) | - | 以字符串序列形式返回的格式化打印 |
| [看跌期权](http://www.rapideuphoria.com/lib_p_r.htm#puts) | - | 将字符串序列输出到文件或设备 |
| [获取TC](http://www.rapideuphoria.com/lib_e_g.htm#getc) | - | 从文件或设备读取下一个字符 |
| [得到](http://www.rapideuphoria.com/lib_e_g.htm#gets) | - | 从文件或设备读取下一行 |
| [获取字节](http://www.rapideuphoria.com/lib_e_g.htm#get_bytes) | - | 从文件或设备中读取接下来的 n 个字节 |
| [提示字符串](http://www.rapideuphoria.com/lib_p_r.htm#prompt_string) | - | 提示用户输入字符串 |
| [获取密钥](http://www.rapideuphoria.com/lib_e_g.htm#get_key) | - | 检查用户按下的键，不要等待 |
| [等待键](http://www.rapideuphoria.com/lib_u_z.htm#wait_key) | - | 等待用户按键 |
| [得到](http://www.rapideuphoria.com/lib_e_g.htm#get) | - | 从文件中读取任何 Euphoria 对象的表示 |
| [提示号](http://www.rapideuphoria.com/lib_p_r.htm#prompt_number) | - | 提示用户输入数字 |
| [价值](http://www.rapideuphoria.com/lib_u_z.htm#value) | - | 从字符串中读取任何 Euphoria 对象的表示 |
| [寻找](http://www.rapideuphoria.com/lib_s_t.htm#seek) | - | 移动到打开文件中的任意字节位置 |
| [在哪里](http://www.rapideuphoria.com/lib_u_z.htm#where) | - | 报告打开文件中的当前字节位置 |
| [当前目录](http://www.rapideuphoria.com/lib_c_d.htm#current_dir) | - | 返回当前目录的名称 |
| [目录](http://www.rapideuphoria.com/lib_c_d.htm#chdir) | - | 更改为新的当前目录 |
| [目录](http://www.rapideuphoria.com/lib_c_d.htm#dir) | - | 返回目录中所有文件的完整信息 |
| [步行目录](http://www.rapideuphoria.com/lib_u_z.htm#walk_dir) | - | 递归遍历目录中的所有文件 |
| [允许中断](http://www.rapideuphoria.com/lib_a_b.htm#allow_break) | - | 是否允许 control-c/control-Break 终止你的程序 |
| [检查中断](http://www.rapideuphoria.com/lib_c_d.htm#check_break) | - | 检查用户是否按下了 control-c 或 control-Break |

## 鼠标支持（DOS32 和 Linux）

在 Windows XP 上，如果您希望 DOS 鼠标在（非全屏）窗口中工作，则必须在 DOS 窗口的属性中禁用快速编辑模式。

| [获取鼠标](http://www.rapideuphoria.com/lib_e_g.htm#get_mouse) | - | 返回鼠标“事件”（点击、移动） |
| [鼠标事件](http://www.rapideuphoria.com/lib_h_o.htm#mouse_events) | - | 选择要监视的鼠标事件 |
| [鼠标指针](http://www.rapideuphoria.com/lib_h_o.htm#mouse_pointer) | - | 显示或隐藏鼠标指针 |

## 操作系统

| [时间](http://www.rapideuphoria.com/lib_s_t.htm#time) | - | 自过去某个固定点以来的秒数 |
| [滴答率](http://www.rapideuphoria.com/lib_s_t.htm#tick_rate) | - | 设置每秒时钟滴答数 (DOS32) |
| [日期](http://www.rapideuphoria.com/lib_c_d.htm#date) | - | 当前的年、月、日、时、分、秒等。 |
| [命令行](http://www.rapideuphoria.com/lib_c_d.htm#command_line) | - | 用于运行该程序的命令行 |
| [获取环境](http://www.rapideuphoria.com/lib_e_g.htm#getenv) | - | 获取环境变量的值 |
| [系统](http://www.rapideuphoria.com/lib_s_t.htm#system) | - | 执行操作系统命令行 |
| [系统执行](http://www.rapideuphoria.com/lib_s_t.htm#system_exec) | - | 执行程序并获取其退出代码 |
| [中止](http://www.rapideuphoria.com/lib_a_b.htm#abort) | - | 终止执行 |
| [睡觉](http://www.rapideuphoria.com/lib_s_t.htm#sleep) | - | 暂停执行一段时间 |
| [平台](http://www.rapideuphoria.com/lib_p_r.htm#platform) | - | 找出我们正在运行的操作系统 |

## 特殊机器相关例程

| [机器函数](http://www.rapideuphoria.com/lib_h_o.htm#machine_func) | - | 具有返回值的专门内部操作 |
| [机器进程](http://www.rapideuphoria.com/lib_h_o.htm#machine_proc) | - | 无返回值的专门内部操作 |

## 调试

| [痕迹](http://www.rapideuphoria.com/lib_s_t.htm#trace) | - | 动态打开或关闭跟踪 |
| [轮廓](http://www.rapideuphoria.com/lib_p_r.htm#profile) | - | 动态打开或关闭分析 |

## 图形和声音

以下例程可让您在屏幕上显示信息。在 DOS 中，PC 屏幕可以置于多种图形模式之一。

以下例程适用于所有文本和像素图形模式。

| [清屏](http://www.rapideuphoria.com/lib_c_d.htm#clear_screen) | - | 清除屏幕 |
| [位置](http://www.rapideuphoria.com/lib_p_r.htm#position) | - | 设置光标所在行和列 |
| [获取位置](http://www.rapideuphoria.com/lib_e_g.htm#get_position) | - | 返回光标所在行和列 |
| [图形模式](http://www.rapideuphoria.com/lib_e_g.htm#graphics_mode) | - | 选择新的像素图形或文本模式（DOS32） |
| [视频配置](http://www.rapideuphoria.com/lib_u_z.htm#video_config) | - | 返回当前模式的参数 |
| [滚动](http://www.rapideuphoria.com/lib_s_t.htm#scroll) | - | 向上或向下滚动文本 |
| [裹](http://www.rapideuphoria.com/lib_u_z.htm#wrap) | - | 控制线在屏幕右边缘换行 |
| [文字颜色](http://www.rapideuphoria.com/lib_s_t.htm#text_color) | - | 设置前景文本颜色 |
| [背景颜色](http://www.rapideuphoria.com/lib_a_b.htm#bk_color) | - | 设置背景颜色 |
| [调色板](http://www.rapideuphoria.com/lib_p_r.htm#palette) | - | 更改一种颜色编号的颜色 (DOS32) |
| [所有调色板](http://www.rapideuphoria.com/lib_a_b.htm#all_palette) | - | 更改所有颜色编号的颜色 (DOS32) |
| [获取所有调色板](http://www.rapideuphoria.com/lib_e_g.htm#get_all_palette) | - | 获取所有颜色的调色板值（DOS32） |
| [读取位图](http://www.rapideuphoria.com/lib_p_r.htm#read_bitmap) | - | 读取位图 (.bmp) 文件并返回调色板和二维像素序列 |
| [保存位图](http://www.rapideuphoria.com/lib_s_t.htm#save_bitmap) | - | 创建一个位图 (.bmp) 文件，给定调色板和二维像素序列 |
| [获取活动页面](http://www.rapideuphoria.com/lib_e_g.htm#get_active_page) | - | 返回当前正在写入的页面（DOS32） |
| [设置活动页面](http://www.rapideuphoria.com/lib_s_t.htm#set_active_page) | - | 更改当前正在写入的页面（DOS32） |
| [获取显示页面](http://www.rapideuphoria.com/lib_e_g.htm#get_display_page) | - | 返回当前显示的页面（DOS32） |
| [设置显示页面](http://www.rapideuphoria.com/lib_s_t.htm#set_display_page) | - | 更改当前显示的页面 (DOS32) |
| [声音](http://www.rapideuphoria.com/lib_s_t.htm#sound) | - | 在 PC 扬声器上发出声音 (DOS32) |

以下例程仅在文本模式下工作

| [光标](http://www.rapideuphoria.com/lib_c_d.htm#cursor) | - | 选择光标形状 |
| [文本行数](http://www.rapideuphoria.com/lib_s_t.htm#text_rows) | - | 设置文本屏幕上的行数 |
| [获取屏幕字符](http://www.rapideuphoria.com/lib_e_g.htm#get_screen_char) | - | 从屏幕上获取一个字符 |
| [put_screen_char](http://www.rapideuphoria.com/lib_p_r.htm#put_screen_char) | - | 在屏幕上放置一个或多个字符 |
| [保存文本图像](http://www.rapideuphoria.com/lib_s_t.htm#save_text_image) | - | 从文本屏幕保存矩形区域 |
| [显示文本图像](http://www.rapideuphoria.com/lib_c_d.htm#display_text_image) | - | 在文本屏幕上显示图像 |

以下例程仅在像素图形模式下工作（DOS32）

| [像素](http://www.rapideuphoria.com/lib_p_r.htm#pixel) | - | 设置一个像素或一组像素的颜色 |
| [获取像素](http://www.rapideuphoria.com/lib_e_g.htm#get_pixel) | - | 读取一个像素或一组像素的颜色 |
| [画线](http://www.rapideuphoria.com/lib_c_d.htm#draw_line) | - | 用直线连接一系列图形点 |
| [多边形](http://www.rapideuphoria.com/lib_p_r.htm#polygon) | - | 画一个n边图形 |
| [椭圆](http://www.rapideuphoria.com/lib_e_g.htm#ellipse) | - | 画一个椭圆或圆 |
| [保存屏幕](http://www.rapideuphoria.com/lib_s_t.htm#save_screen) | - | 将屏幕保存为位图 (.bmp) 文件 |
| [保存图片](http://www.rapideuphoria.com/lib_s_t.htm#save_image) | - | 从像素图形屏幕保存矩形区域 |
| [显示图像](http://www.rapideuphoria.com/lib_c_d.htm#display_image) | - | 在像素图形屏幕上显示图像 |

## 多任务处理

| [任务时钟开始](http://www.rapideuphoria.com/lib_s_t.htm#task_clock_start) | - | 重新启动调度程序的时钟 |
| [任务时钟停止](http://www.rapideuphoria.com/lib_s_t.htm#task_clock_stop) | - | 停止调度程序的时钟 |
| [任务创建](http://www.rapideuphoria.com/lib_s_t.htm#task_create) | - | 创建一个新任务 |
| [任务列表](http://www.rapideuphoria.com/lib_s_t.htm#task_list) | - | 获取所有任务的列表 |
| [任务计划](http://www.rapideuphoria.com/lib_s_t.htm#task_schedule) | - | 安排任务执行 |
| [任务自身](http://www.rapideuphoria.com/lib_s_t.htm#task_self) | - | 返回当前任务的任务id |
| [任务状态](http://www.rapideuphoria.com/lib_s_t.htm#task_status) | - | 任务的当前状态（活动、暂停、终止） |
| [任务挂起](http://www.rapideuphoria.com/lib_s_t.htm#task_suspend) | - | 暂停任务。 |
| [任务产量](http://www.rapideuphoria.com/lib_s_t.htm#task_yield) | - | 产量控制，以便调度程序可以选择要运行的新任务。 |