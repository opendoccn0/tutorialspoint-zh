# C 库 - `<stdlib.h>`

stdlib.h 标头定义了四个变量类型、几个宏以及用于执行通用功能的各种函数。

## 库变量

以下是头文件 `stdlib.h` 中定义的变量类型：

| 编号 | 变量和描述 |
| :--- | :--- |
| 1 | `size_t` 这是无符号整型，是 `sizeof` 关键字的结果。 |
| 2 | `wchar_t` 这是一个宽字符常量大小的整数类型。 |
| 3 | `div_t` 这是 `div` 函数返回的结构。 |
| 4 | `ldiv_t` 这是 `ldiv` 函数返回的结构。 |

## 库宏

以下是头文件 `stdlib.h` 中定义的宏：

| 编号 | 宏及描述 |
| :--- | :--- |
| 1 | `NULL` 该宏是空指针常量的值。 |
| 2 | `EXIT_FAILURE` 这是 `exit` 函数在失败时返回的值。 |
| 3 | `EXIT_SUCCESS` 这是 `exit` 函数成功时返回的值。 |
| 4 | `RAND_MAX` 该宏是 `rand` 函数返回的最大值。 |
| 5 | `MB_CUR_MAX` 该宏是多字节字符集中的最大字节数，不能大于 `MB_LEN_MAX`。 |

## 库函数

以下是头文件 `stdlib.h` 中定义的函数：

| 编号 | 功能说明 |
| :--- | :--- |
| 1 | `double atof(const char *str)` 将参数 `str` 指向的字符串转换为浮点数（`double` 类型）。 |
| 2 | `int atoi(const char *str)` 将参数 `str` 指向的字符串转换为整数（`int` 类型）。 |
| 3 | `long int atol(const char *str)` 将参数 `str` 指向的字符串转换为长整型（`long int` 类型）。 |
| 4 | `double strtod(const char *str, char **endptr)` 将参数 `str` 指向的字符串转换为浮点数（`double` 类型）。 |
| 5 | `long int strtol(const char *str, char **endptr, int base)` 将参数 `str` 指向的字符串转换为长整型（`long int` 类型）。 |
| 6 | `unsigned long int strtoul(const char *str, char **endptr, int base)` 将参数 `str` 指向的字符串转换为无符号长整型（类型为 `unsigned long int`）。 |
| 7 | `void *calloc(size_t nitems, size_t size)` 分配所请求的内存并返回指向它的指针。 |
| 8 | `void free(void *ptr)` 释放先前通过调用 `calloc`、`malloc` 或 `realloc` 分配的内存。 |
| 9 | `void *malloc(size_t size)` 分配所请求的内存并返回指向它的指针。 |
| 10 | `void *realloc(void *ptr, size_t size)` 尝试调整 `ptr` 指向的内存块的大小，该内存块先前是通过调用 `malloc` 或 `calloc` 分配的。 |
| 11 | `void abort(void)` 导致程序异常终止。 |
| 12 | `int atexit(void (*func)(void))` 当程序正常终止时，使指定的函数 `func` 被调用。 |
| 13 | `void exit(int status)` 导致程序正常终止。 |
| 14 | `char *getenv(const char *name)` 搜索 `name` 指向的环境字符串并将关联值返回到该字符串。 |
| 15 | `int system(const char *string)` 由 `string` 指定的命令被传递到主机环境以由命令处理器执行。 |
| 16 | `void *bsearch(const void *key, const void *base, size_t nitems, size_t size, int (*compar)(const void *, const void *))` 执行二分搜索。 |
| 17 | `void qsort(void *base, size_t nitems, size_t size, int (*compar)(const void *, const void*))` 对数组进行排序。 |
| 18 | `int abs(int x)` 返回 `x` 的绝对值。 |
| 19 | `div_t div(int numer, int denom)` 将 `numer`（分子）除以 `denom`（分母）。 |
| 20 | `long int labs(long int x)` 返回 `x` 的绝对值。 |
| 21 | `ldiv_t ldiv(long int numer, long int denom)` 将 `numer`（分子）除以 `denom`（分母）。 |
| 22 | `int rand(void)` 返回 0 到 `RAND_MAX` 范围内的伪随机数。 |
| 23 | `void srand(unsigned int seed)` 此函数为函数 `rand` 使用的随机数生成器提供种子。 |
| 24 | `int mblen(const char *str, size_t n)` 返回参数 `str` 指向的多字节字符的长度。 |
| 25 | `size_t mbstowcs(wchar_t *pwcs, const char *str, size_t n)` 将参数 `str` 指向的多字节字符字符串转换为 `pwcs` 指向的数组。 |
| 26 | `int mbtowc(wchar_t *pwc, const char *str, size_t n)` 检查参数 `str` 指向的多字节字符。 |
| 27 | `size_t wcstombs(char *str, const wchar_t *pwcs, size_t n)` 将数组 `pwcs` 中存储的代码转换为多字节字符并将它们存储在字符串 `str` 中。 |
| 28 | `int wctomb(char *str, wchar_t wchar)` 检查与参数 `wchar` 给出的多字节字符对应的代码。 |

```
if (condVar > someVal) {console.log("xxx")}
```