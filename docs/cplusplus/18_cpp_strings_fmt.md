# C++ 字符串

C++ 提供以下两种类型的字符串表示形式：

*   C 风格的字符串。
*   标准 C++ 引入的字符串类类型。

## C 风格字符串

C 样式字符串起源于 C 语言，并继续在 C++ 中得到支持。该字符串实际上是一个一维字符数组，以空字符 `'\0'` 结尾。因此，以 null 结尾的字符串包含组成字符串的字符，后跟 `null`。

以下声明和初始化创建一个由单词“Hello”组成的字符串。为了将空字符保留在数组末尾，包含该字符串的字符数组的大小比单词“Hello”中的字符数多 1。

```cpp
char 问候语[6] = {'H', 'e', 'l', 'l', 'o', '\0'};
```

如果遵循数组初始化的规则，那么您可以将上面的语句写成如下：

```cpp
字符 问候语[] = "你好";
```

以下是上面定义的字符串在 C/C++ 中的内存表示：

![C/C++ 中的字符串表示](img/2783ddf98fd312c52fbc9dcd95a20b63.png)

实际上，您不会将空字符放置在字符串常量的末尾。C++编译器在初始化数组时自动将 `'\0'` 放在字符串的末尾。让我们尝试打印上述字符串：

[现场演示](http://tpcg.io/OzjL2L)

```cpp
#include <iostream>
using namespace std;

int 主函数() {
    char 问候语[6] = {'H', 'e', 'l', 'l', 'o', '\0'};
    cout << "问候语：";
    cout << 问候语 << endl;
    return 0;
}
```

当上面的代码被编译并执行时，它会产生以下结果：

```
问候语：你好
```

C++ 支持多种操作以 null 结尾的字符串的函数：

| 序号 | 功能与目的 |
| :--- | :--- |
| 1 | `strcpy(s1, s2);` 将字符串 `s2` 复制到字符串 `s1` 中。 |
| 2 | `strcat(s1, s2);` 将字符串 `s2` 连接到字符串 `s1` 的末尾。 |
| 3 | `strlen(s1);` 返回字符串 `s1` 的长度。 |
| 4 | `strcmp(s1, s2);` 如果 `s1` 和 `s2` 相同，则返回 0；如果 `s1`<`s2`，则小于 0；如果 `s1`>`s2`，则大于 0。 |
| 5 | `strchr(s1, ch);` 返回一个指向字符 `ch` 在字符串 `s1` 中第一次出现的位置的指针。 |
| 6 | `strstr(s1, s2);` 返回指向字符串 `s1` 中第一次出现字符串 `s2` 的指针。 |

以下示例使用了上述几个函数：

[现场演示](http://tpcg.io/oA6mP3)

```cpp
#include <iostream>
#include <cstring>
using namespace std;

int 主函数() {
    char str1[10] = "你好";
    char str2[10] = "世界";
    char str3[10];
    int len;

    // 将str1复制到str3
    strcpy(str3, str1);
    cout << "strcpy( str3, str1) : " << str3 << endl;

    // 连接str1和str2
    strcat(str1, str2);
    cout << "strcat( str1, str2): " << str1 << endl;

    // 连接后str1的总长度
    len = strlen(str1);
    cout << "strlen(str1) : " << len << endl;

    return 0;
}
```

当上面的代码被编译并执行时，它会产生如下结果：

```
strcpy（str3，str1）：你好
strcat（str1，str2）：HelloWorld
字符串长度(str1)：10
```

## C++ 中的 String 类

标准 C++ 库提供了一个 `string` 类类型，支持上述所有操作，此外还有更多功能。让我们检查以下示例：

[现场演示](http://tpcg.io/upuWFC)

```cpp
#include <iostream>
#include <string>
using namespace std;

int 主函数() {
    string str1 = "你好";
    string str2 = "世界";
    string str3;
    int len;

    // 将str1复制到str3
    str3 = str1;
    cout << "str3 : " << str3 << endl;

    // 连接str1和str2
    str3 = str1 + str2;
    cout << "str1 + str2 : " << str3 << endl;

    // 连接后str3的总长度
    len = str3.size();
    cout << "str3.size() : " << len << endl;

    return 0;
}
```

当上面的代码被编译并执行时，它会产生如下结果：

```
str3：你好
str1 + str2：你好世界
str3.size() : 10
```