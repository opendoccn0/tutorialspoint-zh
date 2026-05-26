# MFC - 消息和事件

应用程序由各种对象组成。大多数时候，计算机上运行着多个应用程序，操作系统不断被要求执行一些任务。由于可能会出现如此多不可预测的请求，因此操作系统将其留给对象来指定它们想要什么、何时想要以及它们期望什么Behave或结果。

## 概述

*   Microsoft Windows 操作系统无法预测一个对象需要处理什么类型的请求以及另一个对象需要什么类型的分配。
*   为了管理所有这些分配和请求，对象发送消息。
*   每个对象都有责任决定发送什么消息以及何时发送。
*   为了发送消息，控件必须创建事件。
*   为了区分两者，消息的名称通常以 `WM_` 开头，代表窗口消息。
*   事件的名称通常以 `On` 开头，表示一个操作。
*   事件是发送消息的动作。

## 消息图

由于Windows是面向消息的操作系统，因此Windows环境的编程的很大一部分都涉及消息处理。每次发生击键或鼠标单击等事件时，都会向应用程序发送一条消息，然后应用程序必须处理该事件。

*   为了让编译器管理消息，它们应该包含在类定义中。
*   应在类定义的末尾提供 `DECLARE_MESSAGE_MAP` 宏，如以下代码所示。

```cpp
class CMainFrame : public CFrameWnd {
   public:
      CMainFrame();
   protected:
      DECLARE_MESSAGE_MAP()
};
```

*   实际的消息应该列在 `DECLARE_MESSAGE_MAP` 行的正上方。
*   要实现这些消息，您需要创建一个程序正在使用的消息表。
*   该表使用两个定界宏；
*   它以 `BEGIN_MESSAGE_MAP` 宏开始，以 `END_MESSAGE_MAP` 宏结束。
*   `BEGIN_MESSAGE_MAP` 宏采用两个参数，即类的名称和从中派生类的 MFC 类，如以下代码所示。

```cpp
#include <afxwin.h>
class CMainFrame : public CFrameWnd {
   public:
      CMainFrame();
   protected:
      DECLARE_MESSAGE_MAP()
};
CMainFrame::CMainFrame() {

   // Create the window's frame
   Create(NULL, L"MFC Messages Demo", WS_OVERLAPPEDWINDOW,
                                      CRect(120, 100, 700, 480), NULL);
}
class CMessagesApp : public CWinApp {
   public:
      BOOL InitInstance();
};
BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
END_MESSAGE_MAP()
BOOL CMessagesApp::InitInstance(){
   m_pMainWnd = new CMainFrame;
   m_pMainWnd->ShowWindow(SW_SHOW);
   m_pMainWnd->UpdateWindow();
   return TRUE;
}
CMessagesApp theApp;
```

让我们通过创建一个新的 Win32 项目来研究一个简单的示例。

![Win32项目](img/3d336d46b467d07cc5fddceb0f97148f.png)

**步骤 1** - 要创建 MFC 项目，请右键单击该项目并选择“属性”。
**步骤 2** - 在左侧部分，单击配置属性 → 常规。
**步骤 3** - 在“项目默认值”部分中选择“在共享 DLL 中使用 MFC”选项，然后单击“确定”。
**步骤 4** - 我们需要添加一个新的源文件。
**步骤 5** - 右键单击您的项目并选择添加 → 新项目。
**步骤 6** - 在模板部分中，单击 C++ 文件 (.cpp)。

![赢得项目](img/712eaf88775d7f4820f86e9568d032b2.png)

**步骤 7** - 单击“添加”以继续。
**步骤 8** - 现在，在 *.cpp 文件中添加以下代码。

```cpp
#include <afxwin.h>
class CMainFrame : public CFrameWnd {
   public:
      CMainFrame();
   protected:
      DECLARE_MESSAGE_MAP()
};

CMainFrame::CMainFrame() {
   // Create the window's frame
   Create(NULL, L"MFC Messages Demo", WS_OVERLAPPEDWINDOW,
      CRect(120, 100, 700, 480), NULL);
}

class CMessagesApp : public CWinApp {
   public:
      BOOL InitInstance();
};

BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
END_MESSAGE_MAP()
BOOL CMessagesApp::InitInstance() {
   m_pMainWnd = new CMainFrame;
   m_pMainWnd->ShowWindow(SW_SHOW);
   m_pMainWnd->UpdateWindow();
   return TRUE;
}
CMessagesApp theApp;
```

## Windows 消息

Windows 消息有不同类型，例如创建窗口、显示窗口等。以下是一些常用的 Windows 消息。

# Windows 消息与 MFC 宏参考

## 消息映射宏参考

| 信息 | 地图入口 | 描述 |
| --- | --- | --- |
| `WM_ACTIVATE` | `ON_WM_ACTIVATE()` | 当 `CWnd` 对象被激活或停用时，框架调用此成员函数。 |
| `WM_ACTIVATEAPP` | `ON_WM_ACTIVATEAPP()` | 框架向正在激活的任务的所有顶级窗口以及正在停用的任务的所有顶级窗口调用此成员函数。 |
| `WM_APPCOMMAND` | `ON_WM_APPCOMMAND()` | 当用户生成应用程序命令事件时，框架调用此成员函数。 |
| `WM_CANCELMODE` | `WM_CANCELMODE()` | 框架调用该成员函数来通知 `CWnd` 取消任何内部模式。 |
| `WM_CHILDACTIVATE` | `ON_WM_CHILDACTIVATE()` | 如果 `CWnd` 对象是多文档界面 (MDI) 子窗口，则当用户单击窗口的标题栏或激活、移动窗口或调整窗口大小时，框架将调用 `OnChildActivate`。 |
| `WM_CLIPBOARDUPDATE` | `ON_WM_CLIPBOARDUPDATE()` | 当剪贴板的内容发生更改时，框架调用此成员函数。 |
| `WM_CLOSE` | `ON_WM_CLOSE()` | 框架调用此成员函数作为 `CWnd` 或应用程序要终止的信号。 |
| `WM_CONTEXTMENU` | `ON_WM_CONTEXTMENU()` | 当用户在窗口中单击鼠标右键（右键单击）时由框架调用。 |
| `WM_COPYDATA` | `ON_WM_COPYDATA()` | 框架调用此成员函数将数据从一个应用程序复制到另一个应用程序。 |
| `WM_CREATE` | `ON_WM_CREATE()` | 当应用程序请求通过调用 `Create` 或 `CreateEx` 成员函数来创建 Windows 窗口时，框架调用此成员函数。 |
| `WM_CTLCOLOR` | `ON_WM_CTLCOLOR()` | 当即将绘制子控件时，框架调用此成员函数。 |
| `WM_DELETEITEM` | `ON_WM_DELETEITEM()` | The framework calls this member function to inform the owner of an owner-draw list box or combo box that the list box or combo box is destroyed or that items have been removed. |
| `WM_DESTROY` | `ON_WM_DESTROY()` | The framework calls this member function to inform the `CWnd` object that it is being destroyed. |
| `WM_DRAWITEM` | `ON_WM_DRAWITEM()` | The framework calls this member function for the owner of an owner-draw button control, combo-box control, list-box control, or menu when a visual aspect of the control or menu has changed. |
| `WM_DROPFILES` | `ON_WM_DROPFILES()` | The framework calls this member function when the user releases the left mouse button over a window that has registered itself as the recipient of dropped files. |
| `WM_ENABLE` | `ON_WM_ENABLE()` | The framework calls this member function when an application changes the enabled state of the `CWnd` object. Syntax. |
| `WM_HELPINFO` | `ON_WM_HELPINFO()` | Handles F1 Help within the application (using the current context). |
| `WM_HOTKEY` | `ON_WM_HOTKEY()` | The framework calls this member function when the user presses a system-wide hot key. |
| `WM_HSCROLL` | `ON_WM_HSCROLL()` | The framework calls this member function when the user clicks a window's horizontal scroll bar. |
| `WM_KEYDOWN` | `ON_WM_KEYDOWN()` | The framework calls this member function when a nonsystem key is pressed. |
| `WM_KEYUP` | `ON_WM_KEYUP()` | The framework calls this member function when a nonsystem key is released. |
| `WM_KILLFOCUS` | `ON_WM_KILLFOCUS()` | The framework calls this member function immediately before losing the input focus. |
| `WM_LBUTTONDBLCLK` | `ON_WM_LBUTTONDBLCLK()` | The framework calls this member function when the user double-clicks the left mouse button. |
| `WM_LBUTTONDOWN` | `ON_WM_LBUTTONDOWN()` | The framework calls this member function when the user presses the left mouse button. |
| `WM_LBUTTONUP` | `ON_WM_LBUTTONUP()` | The framework calls this member function when the user releases the left mouse button. |
| `WM_MBUTTONDBLCLK` | `ON_WM_MBUTTONDBLCLK()` | The framework calls this member function when the user double-clicks the middle mouse button. |
| `WM_MBUTTONDOWN` | `ON_WM_MBUTTONDOWN()` | The framework calls this member function when the user presses the middle mouse button. |
| `WM_MBUTTONUP` | `ON_WM_MBUTTONUP()` | The framework calls this member function when the user releases the middle mouse button. |
| `WM_MENUSELECT` | `ON_WM_MENUSELECT()` | If the `CWnd` object is associated with a menu, `OnMenuSelect` is called by the framework when the user selects a menu item. |
| `WM_MOUSEACTIVATE` | `ON_WM_MOUSEACTIVATE()` | The framework calls this member function when the cursor is in an inactive window and the user presses a mouse button. |
| `WM_MOUSEHOVER` | `ON_WM_MOUSEHOVER()` | The framework calls this member function when the cursor hovers over the client area of the window for the period of time specified in a prior call to `TrackMouseEvent`. |
| `WM_MOUSEHWHEEL` | `ON_WM_MOUSEHWHEEL()` | The framework calls this member when the current window is composed by the Desktop Window Manager (DWM), and that window is maximized. |
| `WM_MOUSELEAVE` | `ON_WM_MOUSELEAVE()` | The framework calls this member function when the cursor leaves the client area of the window specified in a prior call to `TrackMouseEvent`. |
| `WM_MOUSEMOVE` | `ON_WM_MOUSEMOVE()` | The framework calls this member function when the mouse cursor moves. |
| `WM_MOVE` | `ON_WM_MOVE()` | The framework calls this member function after the `CWnd` object has been moved. |
| `WM_PAINT` | `ON_WM_PAINT()` | The framework calls this member function when Windows or an application makes a request to repaint a portion of an application's window. |
| `WM_SETFOCUS` | `ON_WM_SETFOCUS()` | The framework calls this member function after gaining the input focus. |
| `WM_SIZE` | `ON_WM_SIZE()` | The framework calls this member function after the window's size has changed. |
| `WM_TIMER` | `ON_WM_TIMER()` | The framework calls this member function after each interval specified in the `SetTimer` member function used to install a timer. |
| `WM_VSCROLL` | `ON_WM_VSCROLL()` | The framework calls this member function when the user clicks the window's vertical scroll bar. |
| `WM_WINDOWPOSCHANGED` | `ON_WM_WINDOWPOSCHANGED()` | The framework calls this member function when the size, position, or Z-order has changed as a result of a call to the `SetWindowPos` member function or another window-management function. |

## WM_CREATE 消息处理示例

让我们看一个窗口创建的简单示例。

`WM_CREATE` - 创建称为窗口的对象时，创建对象的框架会发送一条标识为 `ON_WM_CREATE` 的消息。

### 步骤 1
要创建 `ON_WM_CREATE`，请添加 `afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);` 在 `DECLARE_MESSAGE_MAP()` 之前，如下所示。

```cpp
class CMainFrame : public CFrameWnd {
   public:
      CMainFrame();
   protected:
      afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
      DECLARE_MESSAGE_MAP()
};
```

### 步骤 2
在 `BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)` 之后和 `END_MESSAGE_MAP()` 之前添加 `ON_WM_CREATE()`。

```cpp
BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
   ON_WM_CREATE()
END_MESSAGE_MAP()
```

### 步骤 3
这是 `OnCreate()` 的实现。

```cpp
int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct) {
   // Call the base class to create the window
   if (CFrameWnd::OnCreate(lpCreateStruct) == 0) {
      // If the window was successfully created, let the user know
      MessageBox(L"The window has been created!!!");
      // Since the window was successfully created, return 0
      return 0;
   }
   // Otherwise, return -1
   return -1;
}
```

### 步骤 4
现在您的 `*.cpp` 文件将如以下代码所示。

```cpp
#include <afxwin.h>
class CMainFrame : public CFrameWnd {
   public:
      CMainFrame();
   protected:
      afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
      DECLARE_MESSAGE_MAP()
};
CMainFrame::CMainFrame() {
   // Create the window's frame
   Create(NULL, L"MFC Messages Demo", WS_OVERLAPPEDWINDOW,
      CRect(120, 100, 700, 480), NULL);
}
class CMessagesApp : public CWinApp {
   public:
      BOOL InitInstance();
};
BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
   ON_WM_CREATE()
END_MESSAGE_MAP()
int CMainFrame::OnCreate(LPCREATESTRUCT lpCreateStruct) {
   // Call the base class to create the window
   if (CFrameWnd::OnCreate(lpCreateStruct) == 0) {
      // If the window was successfully created, let the user know
      MessageBox(L"The window has been created!!!");
      // Since the window was successfully created, return 0
      return 0;
   }
   // Otherwise, return -1
   return -1;
}
BOOL CMessagesApp::InitInstance() { 
   m_pMainWnd = new CMainFrame;
   m_pMainWnd -> ShowWindow(SW_SHOW);
   m_pMainWnd -> UpdateWindow();
   return TRUE;
}
CMessagesApp theApp;
```

### 步骤 5
编译并执行上述代码后，您将看到以下输出。

![信息](img/749064c24e94919873cf898ad0570ab2.png)

### 步骤 6
当您单击“确定”时，它将显示主窗口。

![信息](img/2eb803536f65be3cc8b009670c39e7c9.png)

## 命令消息

图形应用程序的主要功能之一是提供允许用户与机器交互的 Windows 控件和资源。我们将学习的控件示例有按钮、列表框、组合框等。

我们在上一课中介绍的一种资源是菜单。当用户单击此类控件和资源时，它们可以启动自己的消息。从 Windows 控件或资源发出的消息称为命令消息。

让我们看一个命令消息的简单示例。

为了使您的应用程序能够创建新文档，`CWinApp` 类提供了 `OnFileNew()` 方法。

```cpp
afx_msg void OnFileNew();

BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
   ON_COMMAND(ID_FILE_NEW, CMainFrame::OnFileNew)
END_MESSAGE_MAP()
```

这是方法定义：

```cpp
void CMainFrame::OnFileNew() {
   // Create New file
}
```

## 键盘消息

键盘是连接到计算机的硬件对象。默认情况下，它用于在控件上输入可识别的符号、字母和其他字符。键盘上的每个键都会显示一个符号、字母或这些符号的组合，以指示该键的用途。用户通常按下一个键，该键向程序发送信号。

每个键都有一个操作系统可以识别的代码。该代码称为 `虚拟键代码`。

| Sr.No. | Constant/value & Description |
| :--- | :--- |
| 1 | `VK_LBUTTON` Left mouse button |
| 2 | `VK_RBUTTON` Right mouse button |
| 3 | `VK_CANCEL` Control-break processing |
| 4 | `VK_MBUTTON` Middle mouse button (three-button mouse) |
| 5 | `VK_BACK` BACKSPACE key |
| 6 | `VK_RETURN` ENTER key |
| 7 | `VK_TAB` TAB key |
| 8 | `VK_CLEAR` CLEAR key |
| 9 | `VK_SHIFT` SHIFT key |
| 10 | `VK_CONTROL` CTRL key |
| 11 | `VK_MENU` ALT key |
| 12 | `VK_PAUSE` PAUSE key |
| 13 | `VK_CAPITAL` CAPS LOCK key |
| 14 | `VK_ESCAPE` ESC key |
| 15 | `VK_SPACE` SPACEBAR |
| 16 | `VK_PRIOR` PAGE UP key |
| 17 | `VK_NEXT` PAGE DOWN key |
| 18 | `VK_END` END key |
| 19 | `VK_HOME` HOME key |
| 20 | `VK_LEFT` LEFT ARROW key |
| 21 | `VK_UP` UP ARROW key |
| 22 | `VK_RIGHT` RIGHT ARROW key |
| 23 | `VK_DOWN` DOWN ARROW key |
| 24 | `VK_SELECT` SELECT key |
| 25 | `VK_PRINT` PRINT key |
| 26 | `VK_EXECUTE` EXECUTE key |
| 27 | `VK_SNAPSHOT` PRINT SCREEN key |
| 28 | `VK_INSERT` INS key |
| 29 | `VK_DELETE` DEL key |
| 30 | `VK_NUMPAD0` Numeric keypad 0 key |
| 31 | `VK_NUMPAD1` Numeric keypad 1 key |
| 32 | `VK_NUMPAD2` Numeric keypad 2 key |
| 33 | `VK_NUMPAD3` Numeric keypad 3 key |
| 34 | `VK_NUMPAD4` Numeric keypad 4 key |
| 35 | `VK_NUMPAD5` Numeric keypad 5 key |
| 36 | `VK_NUMPAD6` Numeric keypad 6 key |
| 37 | `VK_NUMPAD7` Numeric keypad 7 key |
| 38 | `VK_NUMPAD8` Numeric keypad 8 key |
| 39 | `VK_NUMPAD9` Numeric keypad 9 key |
| 40 | `VK_MULTIPLY` Multiply key |
| 41 | `VK_ADD` Add key |
| 42 | `VK_SEPARATOR` Separator key |
| 43 | `VK_SUBTRACT` Subtract key |
| 44 | `VK_DECIMAL` Decimal key |
| 45 | `VK_DIVIDE` Divide key |
| 46 | `VK_F1` F1 key |
| 47 | `VK_F2` F2 key |
| 48 | `VK_F3` F3 key |
| 49 | `VK_F4` F4 key |
| 50 | `VK_F5` F5 key |
| 52 | `VK_F6` F6 key |
| 53 | `VK_F7` F7 key |
| 54 | `VK_F8` F8 key |
| 55 | `VK_F9` F9 key |
| 56 | `VK_F10` F10 key |
| 57 | `VK_F11` F11 key |
| 58 | `VK_F12` F12 key |
| 59 | `VK_NUMLOCK` NUM LOCK key |
| 60 | `VK_SCROLL` SCROLL LOCK key |
| 61 | `VK_LSHIFT` Left SHIFT key |
| 62 | `VK_RSHIFT` Right SHIFT key |
| 63 | `VK_LCONTROL` Left CONTROL key |
| 64 | `VK_RCONTROL` Right CONTROL key |

按下某个键会导致 [`WM_KEYDOWN`](https://docs.microsoft.com/en-us/windows/desktop/inputdev/wm-keydown) 或 [`WM_SYSKEYDOWN`](https://docs.microsoft.com/en-us/windows/desktop/inputdev/wm-syskeydown) 消息被放置在线程消息中。这可以定义如下：

```cpp
afx_msg void OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags);
```

让我们看一个简单的例子。

### 步骤 1

这是消息映射。

```cpp
BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
   ON_WM_CREATE()
   ON_WM_KEYDOWN()
END_MESSAGE_MAP()
```

### 步骤 2

这是 `OnKeyDown()` 的实现。

```cpp
void CMainFrame::OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags) {
   switch (nChar) {

      case VK_RETURN:
         MessageBox(L"You pressed Enter");
         break;
      case VK_F1:
         MessageBox(L"Help is not available at the moment");
         break;
      case VK_DELETE:
         MessageBox(L"Can't Delete This");
         break;
      default:
         MessageBox(L"Whatever");
   }
}
```

### 步骤 3

编译并执行上述代码后，您将看到以下输出。

![消息窗口](img/2eb803536f65be3cc8b009670c39e7c9.png)

### 步骤 4

当您按 `Enter` 时，它将显示以下消息。

![消息输出](img/b5332d85a3d272d546ada06dd36f7851.png)

## 鼠标消息

鼠标是连接到计算机的另一个对象，允许用户与机器交互。

*   如果按下鼠标左键，则会发送 `ON_WM_LBUTTONDOWN` 消息。该消息的语法是：
    *   `afx_msg void OnLButtonDown(UINT nFlags, CPoint point)`
*   如果按下鼠标右键，则会发送 `ON_WM_RBUTTONDOWN` 消息。它的语法是：
    *   `afx_msg void OnRButtonDown(UINT nFlags, CPoint point)`
*   类似地，如果释放鼠标左键，则发送 `ON_WM_LBUTTONUP` 消息。它的语法是：
    *   `afx_msg void OnLButtonUp(UINT nFlags, CPoint point)`
*   如果释放鼠标右键，则发送 `ON_WM_RBUTTONUP` 消息。它的语法是：
    *   `afx_msg void OnRButtonUp(UINT nFlags, CPoint point)`

让我们看一个简单的例子。

### 步骤 1

在 `CMainFrame` 类定义中添加以下两个函数，如以下代码所示。

```cpp
class CMainFrame : public CFrameWnd {
   public:
      CMainFrame();
   protected:
      afx_msg void OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags);
      afx_msg void OnLButtonDown(UINT nFlags, CPoint point);
      afx_msg void OnRButtonUp(UINT nFlags, CPoint point);
      DECLARE_MESSAGE_MAP()
};
```

### 步骤 2

添加以下两个消息映射。

```cpp
BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
   ON_WM_KEYDOWN()
   ON_WM_LBUTTONDOWN()
   ON_WM_RBUTTONUP()
END_MESSAGE_MAP()
```

### 步骤 3

这是函数定义。

```cpp
void CMainFrame::OnLButtonDown(UINT nFlags, CPoint point) { 
   CString MsgCoord;
   MsgCoord.Format(L"Left Button at P(%d, %d)", point.x, point.y);
   MessageBox(MsgCoord);
}
void CMainFrame::OnRButtonUp(UINT nFlags, CPoint point) { 
   MessageBox(L"Right Mouse Button Up");
}
```

### 步骤 4

当您运行此应用程序时，您将看到以下输出。

![鼠标消息](img/2eb803536f65be3cc8b009670c39e7c9.png)

### 步骤 5

单击“确定”后，您将看到以下消息。

![鼠标消息](img/eebf92ddda592d682825be03a7fd568a.png)

### 步骤 6

右键单击该窗口。现在，当您释放鼠标右键时，将显示以下消息。

![鼠标消息](img/e5dc683c3d4b4d90458a78f41edf438a.png)