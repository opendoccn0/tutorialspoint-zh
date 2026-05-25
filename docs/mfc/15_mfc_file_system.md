# MFC-文件系统

* * *

在本章中，我们将讨论文件系统的各个组件。

## 驱动器

驱动**器**是连接到计算机的物理设备，用于存储信息。逻辑磁盘、逻辑卷或虚拟磁盘（简称VD或vdisk）是一种虚拟设备，它在计算机系统中的一个或多个物理磁盘驱动器上提供可用存储容量区域。驱动器可以是硬盘、CD ROM、DVD ROM、闪存 (USB) 驱动器、存储卡等。

您要执行的主要操作之一是获取计算机上的驱动器列表。

让我们通过创建一个新的基于 MFC 对话框的应用程序来研究一个简单的示例。

**步骤 1** - 从工具箱中拖动一个按钮，将其标题更改为获取驱动器信息。

**步骤 2** - 删除静态控件的标题（TODO 行）并将其 ID 更改为 IDC_STATIC_TEXT。

![静态字幕](img/af55f4a9d9229eb024b79ffc96afc3d5.png)

**步骤 3** - 右键单击​​按钮并选择添加事件处理程序。

![静态字幕](img/b7e2d36c203be43f9bc0a5ee77d6aa27.png)

**步骤 4** - 选择 BN_CLICKED 消息类型，然后单击“添加和编辑”按钮。

**步骤 5** - 为静态文本控件添加值变量 m_strDrives。

![静态字幕](img/190a1a8da4a6e218093f25b1d702f474.png)

为了支持计算机上的驱动器，Win32 库提供了 Microsoft Window 的 GetLogicalDrives() 函数，该函数将检索当前计算机上所有驱动器的列表。

**步骤 6** - 编译并执行上述代码后，您将看到以下输出。

![静态字幕](img/c64d48f1b32afafe4d71b969d074c368.png)

**步骤 7** - 单击按钮时，您可以看到计算机上的所有驱动器。

![静态字幕](img/23635ed2d6e982649cee5a721df45a70.png)

## 目录

在计算中，**目录**是一种文件系统编目结构，其中包含对其他计算机文件以及可能的其他目录的引用。目录是一个物理位置。它可以处理驱动器上不可用的操作。

让我们通过创建一个新的基于 MFC 对话框的应用程序来研究一个简单的示例

**步骤 1** - 从工具箱中拖动三个按钮。将其标题更改为创建目录、删除目录和移动目录。

**步骤 2** - 将这些按钮的 ID 更改为**IDC_BUTTON_CREATE**、**IDC_BUTTON_DELETE**和**IDC_BUTTON_MOVE**。

**步骤 3** - 删除 TODO 行。

![目录](img/a445873d9a88ff619af42fa628e25ac4.png)

**步骤 4** - 为每个按钮添加事件处理程序。

**步骤 5** - 要创建目录，您可以调用 Win32 库的 CreateDirectory() 方法。

**第 6 步**- 这是“创建”按钮事件处理程序实现，我们将在其中创建一个目录，然后再创建两个子目录。

```
void CMFCDirectoriesDemoDlg::OnBnClickedButtonCreate() {
   // TODO: Add your control notification handler code here
   SECURITY_ATTRIBUTES saPermissions;

   saPermissions.nLength = sizeof(SECURITY_ATTRIBUTES);
   saPermissions.lpSecurityDescriptor = NULL;
   saPermissions.bInheritHandle = TRUE;

   if (CreateDirectory(L"D:\\MFCDirectoryDEMO", &saPermissions) == TRUE)
      AfxMessageBox(L"The directory was created.");
   CreateDirectory(L"D:\\MFCDirectoryDEMO\\Dir1", NULL);
   CreateDirectory(L"D:\\MFCDirectoryDEMO\\Dir2", NULL);
}

```

**步骤7** - 要删除目录，您可以调用Win32 库的**RemoveDirectory()函数。**这是删除按钮事件处理程序的实现。

```
void CMFCDirectoriesDemoDlg::OnBnClickedButtonDelete() {
   // TODO: Add your control notification handler code here
   if (RemoveDirectory(L"D:\\MFCDirectoryDEMO\\Dir1") == TRUE)
      AfxMessageBox(L"The directory has been deleted");
}

```

**步骤 8** - 如果您想移动目录，您还可以调用相同的 MoveFile() 函数。这是移动按钮事件处理程序的实现，我们将在其中创建第一个新目录，然后将 Dir2 移动到该目录。

```
void CMFCDirectoriesDemoDlg::OnBnClickedButtonMove() {
   // TODO: Add your control notification handler code here
   CreateDirectory(L"D:\\MFCDirectory", NULL);

   if (MoveFile(L"D:\\MFCDirectoryDEMO\\Dir1", L"D:\\MFCDirectory\\Dir1") == TRUE)
      AfxMessageBox(L"The directory has been moved");
}

```

**步骤 9** - 编译并执行上述代码后，您将看到以下输出。

![目录](img/d871d3567235a48eb1162062f218fd33.png)

**步骤 10** - 当您单击“创建目录”按钮时，它将创建这些目录。

![目录](img/6d67af275d370a3b95df70cfdb22165c.png)

**步骤 11** - 当您单击“删除目录”按钮时，它将删除 Dir1。

![目录](img/b6b6c09089c604378658d5e83398bb25.png)

## 文件处理

MFC 应用程序中的大部分**文件处理都是与名为****CArchive**的类结合执行的。CArchive 类充当应用程序和用于存储数据或使其可用的介质之间的中继。它允许您以永久二进制形式（通常是磁盘存储）保存复杂的对象网络，该形式在删除这些对象后仍然存在。

以下是 CArchive 类中的方法列表 -

 **| 先生。 | 名称和描述 |
| 1 | **中止**关闭存档而不引发异常。 |
| 2 | **关闭**刷新未写入的数据并断开与**CFile**的连接。 |
| 3 | **冲洗**从存档缓冲区中清除未写入的数据。 |
| 4 | **获取文件**获取此存档的 CFile 对象指针。 |
| 5 | **获取对象模式**从**Serialize**函数调用以确定正在反序列化的对象的版本。 |
| 6 | **缓冲区是否为空**确定缓冲区在 Windows 套接字接收过程中是否已被清空。 |
| 7 | **正在加载**确定存档是否正在加载。 |
| 8 | **正在存储**确定存档是否正在存储。 |
| 9 | **地图对象**将未序列化到文件但可供子对象引用的对象放置在映射中。 |
| 10 | **读**读取原始字节。 |
| 11 | **ReadClass**Reads a class reference previously stored with **WriteClass**. |
| 12 | **ReadObject**Calls an object's Serialize function for loading. |
| 13 | **ReadString**Reads a single line of text. |
| 14 | **SerializeClass**Reads or writes the class reference to the CArchive object depending on the direction of the CArchive. |
| 15 | **SetLoadParams**Sets the size to which the load array grows. Must be called before any object is loaded or before **MapObject** or **ReadObject** is called. |
| 16 | **SetObjectSchema**Sets the object schema stored in the archive object. |
| 17 | **SetStoreParams**Sets the hash table size and the block size of the map used to identify unique objects during the serialization process. |
| 18 | **Write**Writes raw bytes. |
| 19 | **WriteClass**Writes a reference to the **CRuntimeClass** to the CArchive. |
| 20 | **WriteObject**Calls an object's Serialize function for storing. |
| 21 | **WriteString**Writes a single line of text. |**  **这是用于存储和检索数据的运算符列表

| 先生。 | 名称和描述 |
| 1 | **运算符 <<**将对象和原始类型存储到存档中。 |
| 2 | **操作员>>**从存档中加载对象和原始类型。 |

让我们通过创建一个新的基于 MFC 对话框的应用程序来研究一个简单的示例。

**步骤 1** - 拖动一个编辑控件和两个按钮，如下图所示。

![新MFC](img/4c53dfcac86790e54471d20ae5178617.png)

**步骤 2** - 添加控制变量**m_editCtrl**和值变量**m_strEdit**用于编辑控件。

**步骤 3** - 为“打开”和“保存”按钮添加单击事件处理程序。

**步骤 4** - 这是事件处理程序的实现。

```
void CMFCFileProcessingDlg::OnBnClickedButtonOpen() {
   // TODO: Add your control notification handler code here
   UpdateData(TRUE);

   CFile file;

   file.Open(L"ArchiveText.rpr", CFile::modeRead);
   if(file) {
      CArchive ar(&file, CArchive::load);

      ar >> m_strEdit;

      ar.Close();
      file.Close();
   }
   UpdateData(FALSE);
}

void CMFCFileProcessingDlg::OnBnClickedButtonSave() {
   // TODO: Add your control notification handler code here
   UpdateData(TRUE);

   if (m_strEdit.GetLength() == 0) {
      AfxMessageBox(L"You must enter the name of the text.");
      return;
   }
   CFile file;

   file.Open(L"ArchiveText.rpr", CFile::modeCreate | CFile::modeWrite);
   CArchive ar(&file, CArchive::store);
   ar << m_strEdit;

   ar.Close();
   file.Close();
}

```

**步骤 5** - 编译并执行上述代码后，您将看到以下输出。

![新MFC](img/b294a63999ab3d192999b91ac2eff1af.png)

**步骤 6** - 写一些内容并单击“保存”。它将以二进制格式保存数据。

![新MFC](img/cd269acac5b8c8783d5c29085c001df8.png)

**步骤 7** - 从编辑控制中删除测试。单击“打开”时，请观察到再次加载相同的文本。**