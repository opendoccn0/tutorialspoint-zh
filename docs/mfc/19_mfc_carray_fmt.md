# MFC-CArray

`CArray`是最适合以随机或非顺序方式访问的数据的集合。`CArray`类支持类似于C数组的数组，但可以根据需要动态收缩和增长。

- 数组索引始终从位置0开始。
- 当您添加超出当前界限的元素时，您可以决定是固定上限还是使数组扩展。
- 即使某些元素为空，内存也会连续分配到上限。

## 常用成员函数

| 序号 | 函数名与描述 |
| :--- | :--- |
| 1 | **Add** 将一个元素添加到数组末尾；如有必要，增加数组。 |
| 2 | **Append** 将另一个数组追加到数组中；如有必要，增加数组。 |
| 3 | **Copy** 将另一个数组复制到该数组；如有必要，增加数组。 |
| 4 | **ElementAt** 返回对数组内元素指针的临时引用。 |
| 5 | **FreeExtra** 释放当前上限以上所有未使用的内存。 |
| 6 | **GetAt** 返回给定索引处的元素值。 |
| 7 | **GetSize** 获取此数组中的元素数量。 |
| 8 | **GetData** 允许访问数组中的元素。可以为`NULL`。 |
| 9 | **GetUpperBound** 返回最大的有效索引。 |
| 10 | **InsertAt** 在指定索引处插入一个元素（或另一个数组中的所有元素）。 |
| 11 | **IsEmpty** 判断数组是否为空。 |
| 12 | **RemoveAll** 删除该数组中的所有元素。 |
| 13 | **RemoveAt** 删除特定索引处的元素。 |
| 14 | **SetAt** 设置给定索引的值；数组不允许增长。 |
| 15 | **SetAtGrow** 设置给定索引的值；如有必要，增加数组。 |
| 16 | **SetSize** 设置此数组中包含的元素数量。 |

以下是对`CArray`对象的不同操作。

## 创建CArray对象

要创建`CArray`值或对象的集合，必须首先确定集合值的类型。您可以使用现有的基本数据类型之一，例如`int`、`CString`、`double`等，如下所示：

```cpp
CArray<CString, CString> strArray;
```

## 添加项目

要添加项目，您可以使用`CArray::Add()`函数。它在数组末尾添加一个项目。在`OnInitDialog()`中，创建了`CArray`对象并添加了三个名称，如以下代码所示。

```cpp
CArray<CString, CString> strArray;

// Add names to CArray
strArray.Add(L"Ali");
strArray.Add(L"Ahmed");
strArray.Add(L"Mark");
```

## 检索物品

要检索任何项目，您可以使用`CArray::GetAt()`函数。该函数采用一个整数参数作为数组的索引。

**步骤1** - 让我们看一个简单的示例，它将检索所有名称。

```cpp
// Retrive names from CArray
for (int i = 0; i < strArray.GetSize(); i++) {
    m_strText.Append(strArray.GetAt(i) + L"\n");
}
```

**步骤2** - 这是`CMFCCArrayDlg::OnInitDialog()`的完整实现。

```cpp
BOOL CMFCCArrayDlg::OnInitDialog() {
    CDialogEx::OnInitDialog();

    // Set the icon for this dialog. The framework does this automatically
    // when the application's main window is not a dialog
    SetIcon(m_hIcon, TRUE);               // Set big icon
    SetIcon(m_hIcon, FALSE);              // Set small icon

    // TODO: Add extra initialization here
    CArray<CString, CString> strArray;

    // Add names to CArray
    strArray.Add(L"Ali");
    strArray.Add(L"Ahmed");
    strArray.Add(L"Mark");

    // Retrive names from CArray
    for (int i = 0; i < strArray.GetSize(); i++) {
        m_strText.Append(strArray.GetAt(i) + L"\n");
    }

    UpdateData(FALSE);
    return TRUE; // return TRUE unless you set the focus to a control
}
```

**步骤3** - 编译并执行上述代码后，您将看到以下输出。

![检索物品](img/b22d34f0924d1ac1521ebac86abb5dad.png)

## 在中间添加项目

要在数组中间添加项目，可以使用`CArray::InsertAt()`函数。它需要两个参数——第一是索引，第二是值。

让我们在索引1处插入一个新项目，如以下代码所示。

```cpp
BOOL CMFCCArrayDlg::OnInitDialog() {
    CDialogEx::OnInitDialog();

    // Set the icon for this dialog. The framework does this automatically
    // when the application's main window is not a dialog
    SetIcon(m_hIcon, TRUE);             // Set big icon
    SetIcon(m_hIcon, FALSE);            // Set small icon

    // TODO: Add extra initialization here
    CArray<CString, CString> strArray;
    // Add names to CArray
    strArray.Add(L"Ali");
    strArray.Add(L"Ahmed");
    strArray.Add(L"Mark");

    strArray.InsertAt(1, L"Allan");

    // Retrive names from CArray
    for (int i = 0; i < strArray.GetSize(); i++) {
        m_strText.Append(strArray.GetAt(i) + L"\n");
    }

    UpdateData(FALSE);
    return TRUE; // return TRUE unless you set the focus to a control
}
```

当上面的代码被编译并执行时，您将看到以下输出。您现在可以看到Allan的名字被添加为第二个索引。

![添加项目](img/4f8184f9da4b406e944fd6b4a9ed9603.png)

## 更新项目值

要更新数组中间的项目，可以使用`CArray::SetAt()`函数。它需要两个参数——第一是索引，第二是值。

让我们更新数组中的第三个元素，如以下代码所示。

```cpp
BOOL CMFCCArrayDlg::OnInitDialog() {
    CDialogEx::OnInitDialog();

    // Set the icon for this dialog. The framework does this automatically
    // when the application's main window is not a dialog
    SetIcon(m_hIcon, TRUE);                 // Set big icon
    SetIcon(m_hIcon, FALSE);               // Set small icon

    // TODO: Add extra initialization here
    CArray<CString, CString> strArray;

    // Add names to CArray
    strArray.Add(L"Ali");
    strArray.Add(L"Ahmed");
    strArray.Add(L"Mark");

    strArray.InsertAt(1, L"Allan");

    strArray.SetAt(2, L"Salman");

    // Retrive names from CArray
    for (int i = 0; i < strArray.GetSize(); i++) {
        m_strText.Append(strArray.GetAt(i) + L"\n");
    }

    UpdateData(FALSE);
    return TRUE; // return TRUE unless you set the focus to a control
}
```

当上面的代码被编译并执行时，您将看到以下输出。您现在可以看到第三个元素的值已更新。

![更新项目](img/eb9240fa1821bad2f89789ff648475b4.png)

## 复制数组

要将整个数组复制到另一个`CArray`对象中，可以使用`CArray::Copy()`函数。

**步骤1** - 让我们创建另一个数组并复制第一个数组中的所有元素，如以下代码所示。

```cpp
BOOL CMFCCArrayDlg::OnInitDialog() {
    CDialogEx::OnInitDialog();

    // Add "About..." menu item to system menu.

    // IDM_ABOUTBOX must be in the system command range.
    ASSERT((IDM_ABOUTBOX & 0xFFF0) == IDM_ABOUTBOX);
    ASSERT(IDM_ABOUTBOX < 0xF000);
    CMenu* pSysMenu = GetSystemMenu(FALSE);
    if (pSysMenu != NULL) {
        BOOL bNameValid;
        CString strAboutMenu;
        bNameValid = strAboutMenu.LoadString(IDS_ABOUTBOX);
        ASSERT(bNameValid);
        if (!strAboutMenu.IsEmpty()) {
            pSysMenu->AppendMenu(MF_SEPARATOR);
            pSysMenu->AppendMenu(MF_STRING, IDM_ABOUTBOX, strAboutMenu);
        }
    }
    // Set the icon for this dialog. The framework does this automatically
    // when the application's main window is not a dialog
    SetIcon(m_hIcon, TRUE);               // Set big icon
    SetIcon(m_hIcon, FALSE);              // Set small icon

    // TODO: Add extra initialization here
    CArray<CString, CString> strArray;
    // Add names to CArray
    strArray.Add(L"Ali");
    strArray.Add(L"Ahmed");
    strArray.Add(L"Mark");

    strArray.InsertAt(1, L"Allan");

    strArray.SetAt(2, L"Salman");

    CArray<CString, CString> strArray2;
    strArray2.Copy(strArray);
    // Retrive names from CArray
    for (int i = 0; i < strArray2.GetSize(); i++) {
        m_strText.Append(strArray2.GetAt(i) + L"\n");
    }

    UpdateData(FALSE);
    return TRUE; // return TRUE unless you set the focus to a control
}
```

您现在可以看到我们已经从第二个数组中检索了元素，并且输出是相同的，因为我们使用了复制函数。

![复制数组](img/96ddbf90ee61d5f00dedafd828e03d37.png)

## 删除项目

要删除任何特定项目，可以使用`CArray::RemoveAt()`函数。要从列表中删除所有元素，可以使用`CArray::RemoveAll()`函数。

让我们从数组中删除第二个元素。

```cpp
BOOL CMFCCArrayDlg::OnInitDialog() {
    CDialogEx::OnInitDialog();

    SetIcon(m_hIcon, TRUE);             // Set big icon
    SetIcon(m_hIcon, FALSE);            // Set small icon

    // TODO: Add extra initialization here
    CArray<CString, CString> strArray;

    // Add names to CArray
    strArray.Add(L"Ali");
    strArray.Add(L"Ahmed");
    strArray.Add(L"Mark");

    strArray.InsertAt(1, L"Allan");

    strArray.SetAt(2, L"Salman");

    CArray<CString, CString> strArray2;
    strArray2.Copy(strArray);

    strArray2.RemoveAt(1);

    // Retrive names from CArray
    for (int i = 0; i < strArray2.GetSize(); i++) {
        m_strText.Append(strArray2.GetAt(i) + L"\n");
    }

    UpdateData(FALSE);
    return TRUE; // return TRUE unless you set the focus to a control
}
```

当上面的代码被编译并执行时，您将看到以下输出。您现在可以看到名称Allan不再是数组的一部分。

![删除项目](img/55290b33d1f1ed5f476a0ff02d9762e7.png)