# Xamarin - 应用程序清单

* * *

所有 Android 应用程序都有一个**清单文件，**通常称为**AndroidManifest.xml**。清单文件包含应用程序成功运行所需的有关 Android 平台的所有信息。

在这里，我们列出了清单文件的一些重要功能 -

*   它声明了应用程序所需的**最低 API 级别。**

*   它声明应用程序所需的权限，例如相机、位置等。

*   它授予应用程序使用或所需的硬件和软件功能的权限。

*   它列出了应用程序必须链接的库。

以下屏幕截图显示了清单文件。

![Andriod清单](img/3421fbceb4307f341d36737089af5896.png)

**应用程序名称**- 它指的是您的应用程序的标题

**包名称**- 这是用于识别您的应用程序的唯一名称。

**应用程序图标**- 它是显示在 Android 主屏幕上的应用程序图标。

**版本号**- 这是一个单一的数字，用于显示您的应用程序的一个版本比另一个版本更新。

```
<manifest xmlns:android="http://schemas.android.com/apk/res/android" 
   android:versionCode="1" > 

```

**版本名称**- 这是您的应用程序的用户友好版本字符串，用户将在您的应用程序设置和 Google PlayStore 上看到。以下代码显示了版本名称的示例。

```
<manifest xmlns:android="http://schemas.android.com/apk/res/android"     
   android:versionName="1.0.0"> 

```

**最低 Android 版本**- 这是您的应用程序支持的最低 Android 版本平台。

```
<uses-sdk android:minSdkVersion="16" /> 

```

在上面的示例中，我们的最低 Android 版本是 API Level 16，通常称为**JELLY BEAN**。

**目标 Android 版本**- 这是您的应用程序编译所针对的 Android 版本。