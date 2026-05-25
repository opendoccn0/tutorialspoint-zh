# C 库 - `<stdio.h>`

## 库变量

以下是标头 `stdio.h` 中定义的变量类型：

| 编号 | 变量和描述 |
| :--- | :--- |
| 1 | `size_t` 这是无符号整型，是 `sizeof` 关键字的结果。 |
| 2 | `FILE` 这是适合存储文件流信息的对象类型。 |
| 3 | `fpos_t` 这是一种适合存储文件中任何位置的对象类型。 |

## 库宏

以下是头文件 `stdio.h` 中定义的宏：

| 编号 | 宏及描述 |
| :--- | :--- |
| 1 | `NULL` 该宏是空指针常量的值。 |
| 2 | `_IOFBF`、`_IOLBF` 和 `_IONBF` 这些宏扩展为具有不同值的整数常量表达式，适合用作 `setvbuf` 函数的第三个参数。 |
| 3 | `BUFSIZ` 该宏是一个整数，表示 `setbuf` 函数使用的缓冲区的大小。 |
| 4 | `EOF` 该宏是一个负整数，表示已到达文件末尾。 |
| 5 | `FOPEN_MAX` 该宏是一个整数，代表系统能保证同时打开的最大文件数。 |
| 6 | `FILENAME_MAX` 该宏是一个整数，表示适合保存最长可能文件名的 char 数组的最长长度。如果实现没有施加限制，则该值应该是建议的最大值。 |
| 7 | `L_tmpnam` 该宏是一个整数，表示适合保存 `tmpnam` 函数创建的最长可能临时文件名的 char 数组的最长长度。 |
| 8 | `SEEK_CUR`、`SEEK_END` 和 `SEEK_SET` 这些宏在 `fseek` 函数中用于定位文件中的不同位置。 |
| 9 | `TMP_MAX` 该宏是函数 `tmpnam` 可以生成的唯一文件名的最大数量。 |
| 10 | `stderr`、`stdin` 和 `stdout` 这些宏是指向 `FILE` 类型的指针，这些类型对应于标准错误、标准输入和标准输出流。 |

## 库函数

以下是头文件 `stdio.h` 中定义的函数：

| 编号 | 功能说明 |
| :--- | :--- |
| 1 | `int fclose(FILE *stream)` 关闭流。所有缓冲区都被刷新。 |
| 2 | `void clearerr(FILE *stream)` 清除给定流的文件结束和错误指示符。 |
| 3 | `int feof(FILE *stream)` 测试给定流的文件结束指示器。 |
| 4 | `int ferror(FILE *stream)` 测试给定流的错误指示器。 |
| 5 | `int fflush(FILE *stream)` 刷新流的输出缓冲区。 |
| 6 | `int fgetpos(FILE *stream, fpos_t *pos)` 获取流的当前文件位置并将其写入 `pos`。 |
| 7 | `FILE *fopen(const char *filename, const char *mode)` 使用给定模式打开 `filename` 指向的文件名。 |
| 8 | `size_t fread(void *ptr, size_t size, size_t nmemb, FILE *stream)` 将给定流中的数据读入 `ptr` 指向的数组中。 |
| 9 | `FILE *freopen(const char *filename, const char *mode, FILE *stream)` 将新文件名与给定的打开流关联，同时关闭流中的旧文件。 |
| 10 | `int fseek(FILE *stream, long int offset, int origin)` 将流的文件位置设置为给定的偏移量。参数 `offset` 表示从给定位置查找的字节数。 |
| 11 | `int fsetpos(FILE *stream, const fpos_t *pos)` 将给定流的文件位置设置为给定位置。参数 `pos` 是函数 `fgetpos` 给出的位置。 |
| 12 | `long int ftell(FILE *stream)` 返回给定流的当前文件位置。 |
| 13 | `size_t fwrite(const void *ptr, size_t size, size_t nmemb, FILE *stream)` 将 `ptr` 指向的数组中的数据写入给定流。 |
| 14 | `int remove(const char *filename)` 删除给定的文件名，使其无法再访问。 |
| 15 | `int rename(const char *old_filename, const char *new_filename)` 导致 `old_filename` 引用的文件名更改为 `new_filename`。 |
| 16 | `void rewind(FILE *stream)` 将文件位置设置为给定流的文件的开头。 |
| 17 | `void setbuf(FILE *stream, char *buffer)` 定义如何缓冲流。 |
| 18 | `int setvbuf(FILE *stream, char *buffer, int mode, size_t size)` 另一个定义如何缓冲流的函数。 |
| 19 | `FILE *tmpfile(void)` 以二进制更新模式 (`wb+`) 创建临时文件。 |
| 20 | `char *tmpnam(char *str)` 生成并返回不存在的有效临时文件名。 |
| 21 | `int fprintf(FILE *stream, const char *format, ...)` 将格式化输出发送到流。 |
| 22 | `int printf(const char *format, ...)` 将格式化输出发送到标准输出。 |
| 23 | `int sprintf(char *str, const char *format, ...)` 将格式化输出发送到字符串。 |
| 24 | `int vfprintf(FILE *stream, const char *format, va_list arg)` 使用参数列表将格式化输出发送到流。 |
| 25 | `int vprintf(const char *format, va_list arg)` 使用参数列表将格式化输出发送到 `stdout`。 |
| 26 | `int vsprintf(char *str, const char *format, va_list arg)` 使用参数列表将格式化输出发送到字符串。 |
| 27 | `int fscanf(FILE *stream, const char *format, ...)` 从流中读取格式化输入。 |
| 28 | `int scanf(const char *format, ...)` 从 `stdin` 读取格式化输入。 |
| 29 | `int sscanf(const char *str, const char *format, ...)` 从字符串中读取格式化输入。 |
| 30 | `int fgetc(FILE *stream)` 从指定的流中获取下一个字符（无符号字符）并前进该流的位置指示符。 |
| 31 | `char *fgets(char *str, int n, FILE *stream)` 从指定流中读取一行并将其存储到 `str` 指向的字符串中。当读取 (`n-1`) 个字符、读取换行符或到达文件末尾（以先到者为准）时，它会停止。 |
| 32 | `int fputc(int char, FILE *stream)` 将参数 `char` 指定的字符（无符号字符）写入指定的流，并推进流的位置指示符。 |
| 33 | `int fputs(const char *str, FILE *stream)` 将字符串写入指定的流，直到但不包括空字符。 |
| 34 | `int getc(FILE *stream)` 从指定的流中获取下一个字符（无符号字符）并前进该流的位置指示符。 |
| 35 | `int getchar(void)` 从 `stdin` 获取一个字符（无符号字符）。 |
| 36 | `char *gets(char *str)` 从 `stdin` 读取一行并将其存储到 `str` 指向的字符串中。当读取换行符或到达文件末尾时（以先到者为准），它会停止。 |
| 37 | `int putc(int char, FILE *stream)` 将参数 `char` 指定的字符（无符号字符）写入指定的流，并推进流的位置指示符。 |
| 38 | `int putchar(int char)` 将参数 `char` 指定的字符（无符号字符）写入标准输出。 |
| 39 | `int puts(const char *str)` 将字符串写入标准输出，最多但不包括空字符。换行符将附加到输出中。 |
| 40 | `int ungetc(int char, FILE *stream)` 将字符 `char`（无符号字符）推送到指定的流上，以便读取下一个字符。 |
| 41 | `void perror(const char *str)` 将描述性错误消息打印到 `stderr`。首先打印字符串 `str`，后跟一个冒号，然后是一个空格。 |