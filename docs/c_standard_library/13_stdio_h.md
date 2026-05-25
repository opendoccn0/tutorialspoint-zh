# C 库 -<stdio.h></stdio.h>

* * *

stdio.h标头定义了三个变量类型、几个宏以及用于执行输入和输出的各种函数**。**

## 库变量

以下是标头 stdio.h 中定义的变量类型 -

| 先生。 | 变量和描述 |
| 1 | **尺寸_t**这是无符号整型，是**sizeof**关键字的结果。 |
| 2 | **文件**这是适合存储文件流信息的对象类型。 |
| 3 | **fpos_t**这是一种适合存储文件中任何位置的对象类型。 |

## 库宏

以下是头文件 stdio.h 中定义的宏 -

| 先生。 | 宏及描述 |
| 1 | **无效的**该宏是空指针常量的值。 |
| 2 | **_IOFBF、_IOLBF**和**_IONBF**这些宏扩展为具有不同值的整数常量表达式，适合用作**setvbuf**函数的第三个参数。 |
| 3 | **BUFSIZ****该宏是一个整数，表示setbuf**函数使用的缓冲区的大小。 |
| 4 | **EOF**该宏是一个负整数，表示已到达文件末尾。 |
| 5 | **FOPEN_MAX**该宏是一个整数，代表系统能保证同时打开的最大文件数。 |
| 6 | **文件名_最大**该宏是一个整数，表示适合保存最长可能文件名的 char 数组的最长长度。如果实现没有施加限制，则该值应该是建议的最大值。 |
| 7 | **L_tmpnam**该宏是一个整数，表示适合保存**tmpnam**函数创建的最长可能临时文件名的 char 数组的最长长度。 |
| 8 | **SEEK_CUR、SEEK_END**和**SEEK_SET****这些宏在fseek**函数中用于定位文件中的不同位置。 |
| 9 | **TMP_MAX**该宏是函数**tmpnam**可以生成的唯一文件名的最大数量。 |
| 10 | **标准错误、标准输入**和**标准输出**这些宏是指向 FILE 类型的指针，这些类型对应于标准错误、标准输入和标准输出流。 |

## 库函数

以下是头文件 stdio.h 中定义的函数 -

| 先生。 | 功能说明 |
| 1 | [int fclose(文件 *流)](/c_standard_library/c_function_fclose.htm)关闭流。所有缓冲区都被刷新。 |
| 2 | [无效清除（文件*流）](/c_standard_library/c_function_clearerr.htm)清除给定流的文件结束和错误指示符。 |
| 3 | [int feof(文件 *流)](/c_standard_library/c_function_feof.htm)测试给定流的文件结束指示器。 |
| 4 | [int 错误（文件*流）](/c_standard_library/c_function_ferror.htm)测试给定流的错误指示器。 |
| 5 | [int fflush(文件*流)](/c_standard_library/c_function_fflush.htm)刷新流的输出缓冲区。 |
| 6 | [int fgetpos(FILE *stream, fpos_t *pos)](/c_standard_library/c_function_fgetpos.htm)获取流的当前文件位置并将其写入 pos。 |
| 7 | [FILE *fopen(const char *文件名, const char *模式)](/c_standard_library/c_function_fopen.htm)使用给定模式打开 filename 指向的文件名。 |
| 8 | [size_t fread(void *ptr, size_t 大小, size_t nmemb, FILE *stream)](/c_standard_library/c_function_fread.htm)将给定流中的数据读入 ptr 指向的数组中。 |
| 9 | [FILE *freopen(const char *文件名, const char *模式, FILE *流)](/c_standard_library/c_function_freopen.htm)将新文件名与给定的打开流关联，同时关闭流中的旧文件。 |
| 10 | [int fseek(FILE *stream, long int 偏移量, int 来源)](/c_standard_library/c_function_fseek.htm)将流的文件位置设置为给定的偏移量。参数*偏移量表示从给**定*位置查找的字节数。 |
| 11 | [int fsetpos(FILE *stream, const fpos_t *pos)](/c_standard_library/c_function_fsetpos.htm)将给定流的文件位置设置为给定位置。参数*pos*是函数 fgetpos 给出的位置。 |
| 12 | [长整型 ftell(FILE *stream)](/c_standard_library/c_function_ftell.htm)返回给定流的当前文件位置。 |
| 13 | [size_t fwrite(const void *ptr, size_t 大小, size_t nmemb, FILE *stream)](/c_standard_library/c_function_fwrite.htm)将 ptr 指向的数组中的数据写入给定流。 |
| 14 | [int 删除(const char *文件名)](/c_standard_library/c_function_remove.htm)删除给定的文件名，使其无法再访问。 |
| 15 | [int rename(const char *old_filename, const char *new_filename)](/c_standard_library/c_function_rename.htm)导致 old_filename 引用的文件名更改为 new_filename。 |
| 16 | [无效倒带（文件*流）](/c_standard_library/c_function_rewind.htm)将文件位置设置为给定流的文件的开头。 |
| 17 号 | [无效setbuf（文件*流，字符*缓冲区）](/c_standard_library/c_function_setbuf.htm)定义如何缓冲流。 |
| 18 | [int setvbuf(FILE *stream, char *buffer, int 模式, size_t 大小)](/c_standard_library/c_function_setvbuf.htm)另一个定义如何缓冲流的函数。 |
| 19 | [文件*tmpfile（无效）](/c_standard_library/c_function_tmpfile.htm)以二进制更新模式 (wb+) 创建临时文件。 |
| 20 | [字符 *tmpnam(字符 *str)](/c_standard_library/c_function_tmpnam.htm)生成并返回不存在的有效临时文件名。 |
| 21 | [int fprintf(FILE *stream, const char *format, ...)](/c_standard_library/c_function_fprintf.htm)将格式化输出发送到流。 |
| 22 | [int printf(const char *format, ...)](/c_standard_library/c_function_printf.htm)将格式化输出发送到标准输出。 |
| 23 | [int sprintf(char *str, const char *format, ...)](/c_standard_library/c_function_sprintf.htm)将格式化输出发送到字符串。 |
| 24 | [int vfprintf(FILE *stream, const char *format, va_​​list arg)](/c_standard_library/c_function_vfprintf.htm)使用参数列表将格式化输出发送到流。 |
| 25 | [int vprintf(const char *format, va_​​list arg)](/c_standard_library/c_function_vprintf.htm)使用参数列表将格式化输出发送到 stdout。 |
| 26 | [int vsprintf(char *str, const char *format, va_​​list arg)](/c_standard_library/c_function_vsprintf.htm)使用参数列表将格式化输出发送到字符串。 |
| 27 | [int fscanf(FILE *stream, const char *format, ...)](/c_standard_library/c_function_fscanf.htm)从流中读取格式化输入。 |
| 28 | [int scanf(const char *format, ...)](/c_standard_library/c_function_scanf.htm)从 stdin 读取格式化输入。 |
| 29 | [int sscanf(const char *str, const char *format, ...)](/c_standard_library/c_function_sscanf.htm)从字符串中读取格式化输入。 |
| 30 | [int fgetc(文件 *流)](/c_standard_library/c_function_fgetc.htm)从指定的流中获取下一个字符（无符号字符）并前进该流的位置指示符。 |
| 31 | [char *fgets(char *str, int n, FILE *stream)](/c_standard_library/c_function_fgets.htm)从指定流中读取一行并将其存储到 str 指向的字符串中。当读取 (n-1) 个字符、读取换行符或到达文件末尾（以先到者为准）时，它会停止。 |
| 32 | [int fputc(int char, FILE *stream)](/c_standard_library/c_function_fputc.htm)将参数 char 指定的字符（无符号字符）写入指定的流，并推进流的位置指示符。 |
| 33 | [int fputs(const char *str, FILE *stream)](/c_standard_library/c_function_fputs.htm)将字符串写入指定的流，直到但不包括空字符。 |
| 34 | [int getc(文件 *流)](/c_standard_library/c_function_getc.htm)从指定的流中获取下一个字符（无符号字符）并前进该流的位置指示符。 |
| 35 | [int getchar(无效)](/c_standard_library/c_function_getchar.htm)从 stdin 获取一个字符（无符号字符）。 |
| 36 | [char *gets(char *str)](/c_standard_library/c_function_gets.htm)从 stdin 读取一行并将其存储到 str 指向的字符串中。当读取换行符或到达文件末尾时（以先到者为准），它会停止。 |
| 37 | [int putc(int char, FILE *stream)](/c_standard_library/c_function_putc.htm)将参数 char 指定的字符（无符号字符）写入指定的流，并推进流的位置指示符。 |
| 38 | [int putchar(int char)](/c_standard_library/c_function_putchar.htm)将参数 char 指定的字符（无符号字符）写入标准输出。 |
| 39 | [int put(const char *str)](/c_standard_library/c_function_puts.htm)将字符串写入标准输出，最多但不包括空字符。换行符将附加到输出中。 |
| 40 | [int ungetc(int char, FILE *stream)](/c_standard_library/c_function_ungetc.htm)将字符 char（无符号字符）推送到指定的流上，以便读取下一个字符。 |
| 41 | [无效 perror(const char *str)](/c_standard_library/c_function_perror.htm)将描述性错误消息打印到 stderr。首先打印字符串 str，后跟一个冒号，然后是一个空格。 |