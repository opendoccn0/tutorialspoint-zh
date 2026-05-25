# MFC-字符串

* * *

**字符串**是表示字符序列的对象。C 样式字符串起源于 C 语言，并继续在 C++ 中得到支持。

*   该字符串实际上是一个一维字符数组，以空字符“\0”结尾。

*   以 null 结尾的字符串包含组成该字符串的字符，后跟一个 null。

这是字符数组的简单示例。

```
char word[12] = { 'H', 'e', 'l', 'l', 'o', ' ', 'W', 'o', 'r', 'l', 'd', '\0' };

```

以下是另一种表示方式。

```
char word[] = "Hello, World";

```

**Microsoft 基础类 (MFC) 库提供了一个名为CString**的类来操作字符串。以下是 CString 的一些重要特性。

*   CString 没有基类。

*   CString 对象由可变长度的字符序列组成。

*   CString 使用类似于 Basic 的语法提供函数和运算符。

*   连接和比较运算符以及简化的内存管理使 CString 对象比普通字符数组更易于使用。

这是 CString 的构造函数。

| 先生。 | 方法及说明 |
| 1 | **字符串**以多种方式构造 CString 对象 |

这是数组方法的列表 -

| 先生。 | 方法及说明 |
| 1 | **获取长度**返回 CString 对象中的字符数。 |
| 2 | **是空的**测试 CString 对象是否不包含字符。 |
| 3 | **空的**强制字符串长度为 0。 |
| 4 | **获取**返回指定位置的字符。 |
| 5 | **设置时间**在指定位置设置一个字符。 |

这是比较方法的列表 -

| 先生。 | 方法及说明 |
| 1 | **比较**比较两个字符串（区分大小写）。 |
| 2 | **不区分大小写比较**比较两个字符串（不区分大小写）。 |

这是提取方法的列表 -

| 先生。 | 方法及说明 |
| 1 | **中**提取字符串的中间部分（如 Basic MID$ 函数）。 |
| 2 | **左边**提取字符串的左侧部分（如 Basic LEFT$ 函数）。 |
| 3 | **正确的**提取字符串的右侧部分（如 Basic RIGHT$ 函数）。 |
| 4 | **跨度包括**从字符串中提取给定字符集中的字符。 |
| 5 | **跨度排除**从字符串中提取不属于给定字符集中的字符。 |

这是转换方法的列表。

| 先生。 | 方法及说明 |
| 1 | **化妆鞋面**将此字符串中的所有字符转换为大写字符。 |
| 2 | **下层**将此字符串中的所有字符转换为小写字符。 |
| 3 | **反转**反转该字符串中的字符。 |
| 4 | **格式**像 sprintf 一样格式化字符串。 |
| 5 | **向左修剪**修剪字符串中的前导空白字符。 |
| 6 | **右修剪**修剪字符串中的尾随空白字符。 |

这是搜索方法的列表。

| 先生。 | 方法及说明 |
| 1 | **寻找**查找较大字符串中的字符或子字符串。 |
| 2 | **反向查找**查找较大字符串中的字符；从末尾开始。 |
| 3 | **查找其中一个**从集合中查找第一个匹配的字符。 |

这是缓冲区访问方法的列表。

| 先生。 | 方法及说明 |
| 1 | **获取缓冲区**返回指向 CString 中字符的指针。 |
| 2 | **获取缓冲区设置长度**返回指向 CString 中字符的指针，截断为指定长度。 |
| 3 | **释放缓冲区**释放对 GetBuffer 返回的缓冲区的控制 |
| 4 | **免费额外**通过释放先前分配给该字符串的任何额外内存来消除该字符串对象的任何开销。 |
| 5 | **锁缓冲区**禁用引用计数并保护缓冲区中的字符串。 |
| 6 | **解锁缓冲区**启用引用计数并释放缓冲区中的字符串。 |

以下是 Windows 特定方法的列表。

| 先生。 | 方法及说明 |
| 1 | **分配系统字符串**从 CString 数据分配 BSTR。 |
| 2 | **设置系统字符串**使用 CString 对象中的数据设置现有 BSTR 对象。 |
| 3 | **加载字符串**从 Windows CE 资源加载现有的 CString 对象。 |

以下是对 CString 对象的不同操作 -

## 创建字符串

您可以通过使用字符串文字或创建 CString 类的实例来创建字符串。

```
BOOL CMFCStringDemoDlg::OnInitDialog() {

   CDialogEx::OnInitDialog();

   // Set the icon for this dialog. The framework does this automatically
   // when the application's main window is not a dialog
   SetIcon(m_hIcon, TRUE);         // Set big icon
   SetIcon(m_hIcon, FALSE);       // Set small icon

   CString string1 = _T("This is a string1");
   CString string2("This is a string2");

   m_strText.Append(string1 + L"\n");
   m_strText.Append(string2);

   UpdateData(FALSE);

   return TRUE; // return TRUE unless you set the focus to a control
}

```

当上面的代码被编译并执行时，您将看到以下输出。

![创建字符串](img/94b7449ce40da1b48f3d5115d737f7d6.png)

## 空字符串

您可以通过使用空字符串文字或使用 CString::Empty() 方法来创建空字符串。您还可以使用布尔属性 isEmpty 检查字符串是否为空。

```
BOOL CMFCStringDemoDlg::OnInitDialog() {
   CDialogEx::OnInitDialog();

   // Set the icon for this dialog. The framework does this automatically
   // when the application's main window is not a dialog
   SetIcon(m_hIcon, TRUE);            // Set big icon
   SetIcon(m_hIcon, FALSE);           // Set small icon

   CString string1 = _T("");
   CString string2;
   string2.Empty();

   if(string1.IsEmpty())
      m_strText.Append(L"String1 is empty\n");
   else
      m_strText.Append(string1 + L"\n");

   if(string2.IsEmpty())
      m_strText.Append(L"String2 is empty");
   else
      m_strText.Append(string2);
   UpdateData(FALSE);
   return TRUE; // return TRUE unless you set the focus to a control
}

```

编译并执行上述代码后，您将看到以下输出。

![空字符串](img/01e36b49ccb051723ffa19cd88c97ead.png)

## 字符串连接

要连接两个或多个字符串，可以使用 + 运算符连接两个字符串或使用 CString::Append() 方法。

```
BOOL CMFCStringDemoDlg::OnInitDialog() {
   CDialogEx::OnInitDialog();

   // Set the icon for this dialog. The framework does this automatically
   // when the application's main window is not a dialog
   SetIcon(m_hIcon, TRUE);              // Set big icon
   SetIcon(m_hIcon, FALSE);              // Set small icon

   //To concatenate two CString objects
   CString s1 = _T("This ");           // Cascading concatenation
   s1 += _T("is a ");
   CString s2 = _T("test");
   CString message = s1;
   message.Append(_T("big ") + s2);
   // Message contains "This is a big test".

   m_strText = L"message: " + message;

   UpdateData(FALSE);

   return TRUE; // return TRUE unless you set the focus to a control
}

```

编译并执行上述代码后，您将看到以下输出。

![字符串连接](img/9f2cbabe5c6704b38d1515f2510b0380.png)

## 字符串长度

要查找字符串的长度，可以使用 CString::GetLength() 方法，该方法返回 CString 对象中的字符数。

```
BOOL CMFCStringDemoDlg::OnInitDialog() {
   CDialogEx::OnInitDialog();

   // Set the icon for this dialog. The framework does this automatically
   // when the application's main window is not a dialog
   SetIcon(m_hIcon, TRUE);              // Set big icon
   SetIcon(m_hIcon, FALSE);              // Set small icon

   CString string1 = _T("This is string 1");
   int length = string1.GetLength();
   CString strLen;

   strLen.Format(L"\nString1 contains %d characters", length);
   m_strText = string1 + strLen;

   UpdateData(FALSE);

   return TRUE; // return TRUE unless you set the focus to a control
}

```

编译并执行上述代码后，您将看到以下输出。

![字符串长度](img/e8471813900dbdbd6c4aa29d9f4135b2.png)

## 字符串比较

要比较两个字符串变量，可以使用 == 运算符

```
BOOL CMFCStringDemoDlg::OnInitDialog() {
   CDialogEx::OnInitDialog();

   // Set the icon for this dialog. The framework does this automatically
   // when the application's main window is not a dialog
   SetIcon(m_hIcon, TRUE);            // Set big icon
   SetIcon(m_hIcon, FALSE);          // Set small icon

   CString string1 = _T("Hello");
   CString string2 = _T("World");

   CString string3 = _T("MFC Tutorial");
   CString string4 = _T("MFC Tutorial");

   if (string1 == string2)
      m_strText = "string1 and string1 are same\n";
   else
      m_strText = "string1 and string1 are not same\n";

   if (string3 == string4)
      m_strText += "string3 and string4 are same";
   else
      m_strText += "string3 and string4 are not same";

   UpdateData(FALSE);

   return TRUE; // return TRUE unless you set the focus to a control
}

```

编译并执行上述代码后，您将看到以下输出。

![字符串比较](img/6c1686b5bf01b9d4e224791e24d669f6.png)