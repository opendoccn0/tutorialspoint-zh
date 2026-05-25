# C 库 - string.h

`string.h`标头定义了一种变量类型、一个宏以及用于操作字符数组的各种函数。

## 库变量

以下是标头 `string.h` 中定义的变量类型：

| 序号 | 变量和描述 |
| :--- | :--- |
| 1 | `size_t` 这是无符号整型，是 `sizeof` 关键字的结果。 |

## 库宏

以下是头文件 `string.h` 中定义的宏：

| 序号 | 宏及描述 |
| :--- | :--- |
| 1 | `NULL` 该宏是空指针常量的值。 |

## 库函数

以下是头文件 `string.h` 中定义的函数：

| 序号 | 功能说明 |
| :--- | :--- |
| 1 | `void *memchr(const void *str, int c, size_t n)` 在参数 `str` 所指向的字符串的前 n 个字节中搜索字符 c （无符号字符）的第一次出现。 |
| 2 | `int memcmp(const void *str1, const void *str2, size_t n)` 比较 `str1` 和 `str2` 的前 n 个字节。 |
| 3 | `void *memcpy(void *dest, const void *src, size_t n)` 将 n 个字符从 `src` 复制到 `dest`。 |
| 4 | `void *memmove(void *dest, const void *src, size_t n)` 另一个将 n 个字符从 `src` 复制到 `dest` 的函数。 |
| 5 | `void *memset(void *str, int c, size_t n)` 将字符 c （无符号字符）复制到参数 `str` 所指向的字符串的前 n 个字符。 |
| 6 | `char *strcat(char *dest, const char *src)` 将 `src` 指向的字符串附加到 `dest` 指向的字符串的末尾。 |
| 7 | `char *strncat(char *dest, const char *src, size_t n)` 将 `src` 指向的字符串附加到 `dest` 指向的字符串末尾，最多 n 个字符长。 |
| 8 | `char *strchr(const char *str, int c)` 在参数 `str` 所指向的字符串中搜索字符 c （无符号字符）的第一次出现。 |
| 9 | `int strcmp(const char *str1, const char *str2)` 将 `str1` 指向的字符串与 `str2` 指向的字符串进行比较。 |
| 10 | `int strncmp(const char *str1, const char *str2, size_t n)` 最多比较 `str1` 和 `str2` 的前 n 个字节。 |
| 11 | `int strcoll(const char *str1, const char *str2)` 比较字符串 `str1` 和 `str2`。结果取决于位置的 `LC_COLLATE` 设置。 |
| 12 | `char *strcpy(char *dest, const char *src)` 将 `src` 指向的字符串复制到 `dest`。 |
| 13 | `char *strncpy(char *dest, const char *src, size_t n)` 将 `src` 指向的字符串中最多 n 个字符复制到 `dest`。 |
| 14 | `size_t strcspn(const char *str1, const char *str2)` 计算 `str1` 的初始段的长度，该段完全由 `str2` 中不存在的字符组成。 |
| 15 | `char *strerror(int errnum)` 在内部数组中搜索错误号 `errnum` 并返回指向错误消息字符串的指针。 |
| 16 | `size_t strlen(const char *str)` 计算字符串 `str` 的长度，直到但不包括终止空字符。 |
| 17 | `char *strpbrk(const char *str1, const char *str2)` 查找字符串 `str1` 中与 `str2` 中指定的任何字符匹配的第一个字符。 |
| 18 | `char *strrchr(const char *str, int c)` 在参数 `str` 指向的字符串中搜索字符 c （无符号字符）的最后一次出现。 |
| 19 | `size_t strspn(const char *str1, const char *str2)` 计算 `str1` 的初始段的长度，该段完全由 `str2` 中的字符组成。 |
| 20 | `char *strstr(const char *haystack, const char *needle)` 查找出现在字符串 `haystack` 中的整个字符串 `needle`（不包括终止空字符）的第一次出现。 |
| 21 | `char *strtok(char *str, const char *delim)` 将字符串 `str` 分成一系列由 `delim` 分隔的标记。 |
| 22 | `size_t strxfrm(char *dest, const char *src, size_t n)` 将字符串 `src` 的前 n 个字符转换为当前语言环境，并将它们放入字符串 `dest` 中。 |