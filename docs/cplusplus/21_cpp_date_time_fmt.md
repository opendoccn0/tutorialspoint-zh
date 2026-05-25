# C++ 日期和时间

C++ 标准库没有提供正确的日期类型。C++ 从 C 继承了用于日期和时间操作的结构和函数。要访问与日期和时间相关的函数和结构，您需要在 C++ 程序中包含 `<ctime>` 头文件。

有四种与时间相关的类型：`clock_t`、`time_t`、`size_t` 和 `tm`。类型——`clock_t`、`size_t` 和 `time_t` 能够将系统时间和日期表示为某种整数。

结构类型 `tm` 以 C 结构的形式保存日期和时间，具有以下元素：

```cpp
struct tm {
   int tm_sec;   // seconds of minutes from 0 to 61
   int tm_min;   // minutes of hour from 0 to 59
   int tm_hour;  // hours of day from 0 to 24
   int tm_mday;  // day of month from 1 to 31
   int tm_mon;   // month of year from 0 to 11
   int tm_year;  // year since 1900
   int tm_wday;  // days since sunday
   int tm_yday;  // days since January 1st
   int tm_isdst; // hours of daylight savings time
}
```

以下是我们在 C 或 C++ 中处理日期和时间时使用的重要函数。所有这些函数都是标准 C 和 C++ 库的一部分，您可以参考下面给出的 C++ 标准库来检查它们的详细信息。

| 先生编号 | 功能与目的 |
| --- | --- |
| 1 | `time_t time(time_t *time);` 这将返回系统当前的日历时间，以自 1970 年 1 月 1 日以来经过的秒数表示。如果系统没有时间，则返回 0.1。 |
| 2 | `char *ctime(const time_t *time);` 这将返回一个指向格式为 `day Month Year Hours:Mines:Second Year\n\0` 的字符串的指针。 |
| 3 | `struct tm *localtime(const time_t *time);` 这将返回一个指向表示本地时间的 `tm` 结构的指针。 |
| 4 | `clock_t clock(void);` 这将返回一个近似于调用程序已运行时间的值。如果时间不可用，则返回值 0.1。 |
| 5 | `char * asctime ( const struct tm * time );` 这将返回一个指向字符串的指针，该字符串包含时间所指向的结构中存储的信息，转换为以下形式：`Day Month Date Hours:Minutes:Seconds Year\n\0` |
| 6 | `struct tm *gmtime(const time_t *time);` 这会以 `tm` 结构的形式返回指向时间的指针。时间以协调世界时 (UTC) 表示，本质上是格林威治标准时间 (GMT)。 |
| 7 | `time_t mktime(struct tm *time);` 这将返回与 `time` 所指向的结构中找到的时间等效的日历时间。 |
| 8 | `double difftime ( time_t time2, time_t time1 );` 此函数计算 `time1` 和 `time2` 之间的秒差。 |
| 9 | `size_t strftime();` 该函数可用于将日期和时间格式化为特定格式。 |

## 当前日期和时间

假设您想要检索当前系统日期和时间，可以是本地时间，也可以是协调世界时 (UTC)。以下是实现相同目标的示例：

[现场演示](http://tpcg.io/DHKMA9)

```cpp
#include <iostream>
#include <ctime>

using namespace std;

int main() {
   // current date/time based on current system
   time_t now = time(0);

   // convert now to string form
   char* dt = ctime(&now);

   cout << "The local date and time is: " << dt << endl;

   // convert now to tm struct for UTC
   tm *gmtm = gmtime(&now);
   dt = asctime(gmtm);
   cout << "The UTC date and time is:"<< dt << endl;
}
```

当上面的代码被编译并执行时，它会产生以下结果：

```
The local date and time is: Sat Jan  8 20:07:41 2011

The UTC date and time is:Sun Jan  9 03:07:41 2011
```

## 使用 struct tm 设置时间格式

在 C 或 C++ 中处理日期和时间时，`tm` 结构非常重要。该结构以如上所述的 C 结构形式保存日期和时间。大多数时候相关函数都使用 `tm` 结构。以下是一个使用各种日期和时间相关函数和 `tm` 结构的示例：

在本章中使用结构时，我假设您对 C 结构以及如何使用箭头 `->` 运算符访问结构成员有基本的了解。

[现场演示](http://tpcg.io/SMnO0N)

```cpp
#include <iostream>
#include <ctime>

using namespace std;

int main() {
   // current date/time based on current system
   time_t now = time(0);

   cout << "Number of sec since January 1,1970 is:: " << now << endl;

   tm *ltm = localtime(&now);

   // print various components of tm structure.
   cout << "Year:" << 1900 + ltm->tm_year<<endl;
   cout << "Month: "<< 1 + ltm->tm_mon<< endl;
   cout << "Day: "<< ltm->tm_mday << endl;
   cout << "Time: "<< 5+ltm->tm_hour << ":";
   cout << 30+ltm->tm_min << ":";
   cout << ltm->tm_sec << endl;
}
```

当上面的代码被编译并执行时，它会产生以下结果：

```
Number of sec since January 1,1970 is:: 1588485717
Year:2020
Month: 5
Day: 3
Time: 11:31:57
```