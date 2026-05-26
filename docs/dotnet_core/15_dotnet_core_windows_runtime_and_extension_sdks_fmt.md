# Windows 运行时和扩展 SDK

## Windows 运行时组件

Windows 运行时组件是独立的对象，您可以通过任何语言（包括 C#、Visual Basic、JavaScript 和 C++）实例化和使用它们。除了我们在上一章中看到的 .NET Core 元包之外，UWP 应用程序还默认引用通用 Windows SDK。

![通用Windows SDK](img/29edba9e855c1a17c734e3ab9dccabb1.png)

通用 Windows 是对 Windows 运行时的引用，它已被纳入一系列 API 合约中。

## API 合约

设备系列中的 API 集被细分为称为 API 合约的细分部分。您可以在此处找到不同 API 合约的列表[https://msdn.microsoft.com/en-us/library/windows/apps/dn706135.aspx](https://msdn.microsoft.com/en-us/library/windows/apps/dn706135.aspx)

![应用程序编程接口](img/602122f3ebb54fa4d6529ba7bd1790d1.png)

Windows 运行时内的大多数 API 都被纳入单个合约中。现在让我们在 API 合约页面上搜索 `Universal` 关键字。

![API 合约页面](img/ee67e5bd7997ffd3a6ca25db30351fd3.png)

您可以看到各种 API 的链接，还可以看到 `Universal` 系列非常庞大，有 12 页的文档。

您还可以在此页面搜索电话API合约。

![电话API](img/92b4a0b503f8d459b6df711e1ef048a1.png)

现在让我们单击`Windows.Phone.PhoneContract`并向下滚动；您现在将看到手机或移动设备的电池信息。

![电池信息](img/fec2aecd2bc6813375b24d37519c6250.png)

如果您想在已有信息的基础上添加此信息，那么您应该手动添加引用。

## 添加 SDK 引用

现在让我们转到 Visual Studio 并右键单击“解决方案资源管理器”中的“引用”。

选择`添加引用...`

![添加参考文献](img/ca5ea231a6d8f7277d95f6ebe434f0ad.png)

您现在可以看到通用 Windows 的新参考类别；此类别下有 `Core`，指的是核心通用 Windows API 合约。

![API合约](img/393b2df98dd559ce2f6c7f2a5906d4ff.png)

*   扩展允许我们扩展功能，您将看到不同的参考移动、桌面和其他扩展。
*   有不同的 SKD 扩展，您可以在顶部添加以获得更多 API。
*   您还可以看到不同的版本。因此，请确保您获取最新版本以获得更新的 API，然后单击“确定”。

![更新的API](img/48c7adacfb279836a1570037f376a5bf.png)

您现在可以看到`UWP 的 Windows Mobile 扩展`已添加为参考。