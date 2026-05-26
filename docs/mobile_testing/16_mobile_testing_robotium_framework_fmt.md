# 移动测试 - Robotium Framework

***

`Robotium` 是一个开源测试框架，用于为 `Android` 应用程序编写自动灰盒测试用例。在`Robotium`的支持下，测试用例开发人员可以编写跨越多个`Android`活动的功能、系统和验收测试场景。

`Robotium` 既可用于测试源代码可用的应用程序，也可用于测试仅 `APK` 文件可用的应用程序。

## Robotium 的好处

*   易于编写，代码较短。编写可靠的测试用例所需的时间最少。
*   您可以开发强大的测试用例，而无需了解被测应用程序。
*   该框架自动处理多个 `Android` 活动。与标准仪器测试相比，测试用例的可读性大大提高。
*   自动计时和延迟。
*   自动跟随当前活动。
*   自动查找视图。
*   自动做出自己的决定（例如：何时滚动等）
*   `Android`平台无需修改。
*   测试执行速度很快。
*   由于运行时绑定到 `GUI` 组件，测试用例更加稳健。
*   与 `Maven` 或 `Ant` 顺利集成。

## Robotium 的缺点

*   `Robotium` 无法处理 `Flash` 或 `Web` 组件。
*   它一次仅处理一个应用程序。
*   它无法使用 `Robotium` 模拟点击软键盘（需要使用`enterText()`在 `EditText` 字段中输入文本）
*   `Robotium` 无法与状态栏通知交互 - 即拉下通知区域并单击指定的通知。
*   可能有点慢，尤其是在旧设备上运行。

## 如何使用 Robotium

**步骤 1** - 使用 `Robotium` 的先决条件是 `Java SDK`（最低 1.6）。如果您的系统上没有安装 `Java`，请按照以下步骤操作。

*   [从Oracle 技术网](http://www.oracle.com/technetwork/java/javase/downloads/index.html)下载 `JDK` 和 `JRE`
*   接受许可协议。
*   安装 `JDK` 和 `JRE`。
*   设置环境变量，如下面的屏幕截图所示。

![环境变量](img/ea825d014ff6eed3a9212d49d7e0ddeb.png)

**步骤 2** - 从[Android Studio下载 Android Studio](http://developer.android.com/sdk/index.html)

*   双击 `exe` 并运行安装程序。
*   继续使用所有默认选项。
*   设置 `ANDROID_HOME`。

**步骤 3** - 安装 `Android` 映像和工具。

*   单击 `SDK` 管理器 -

![SDK管理器](img/1e81b4a2336e0d14bc9c7d64ba56278e.png)

*   选择必要的包。例如，如果我们正在为 `Android 4.4.2` 构建应用程序，请确保在“工具”部分下检查以下软件包 -
    *   `Android SDK` 工具修订版 22.6.3
    *   `Android` 平台工具 rev 19.0.1
    *   `Android SDK` 构建工具版本 19.1

**步骤 4** - 创建 `Android` 虚拟设备。

*   打开 `Android Studio`，然后单击工具栏中的 `AVD Manager`。`AVD` 允许我们测试和运行我们的 `Android` 应用程序。

![AVD管理器](img/bbd993fe152c3ce25a2caeb1749f00df.png)

*   对 `Nexus5 AVD` 使用以下设置 -
    *   设备 - `Nexus 5`（4.95、1080 x 1920；xxhdpi）
    *   目标 - `Google API x86 (Google Inc.) - API` 级别 19
    *   （确保您选择名称中包含 `Google API` 的目标。）
    *   `CPU` - 英特尔凌动 (`x86`)
    *   选中使用主机 `GPU` 复选框
    *   单击“确定”
*   您现在应该在 `AVD` 管理器中看到您创建的 `AVD`，您可以在其中启动它、删除它或创建另一个！

**步骤 5** - 从[RobotiumTech](https://github.com/RobotiumTech/robotium/wiki/Downloads)下载 `Robotium Jar` 文件

## 使用 Robotium 测试应用程序

要使用 `Robotium` 测试应用程序，请按照以下步骤操作 -

**步骤 1** - 在 `Android Studio` 中创建一个名为“`RobotiumTest`”的测试项目。

![机器人测试](img/da2266709cb6207b118b2433dfb0303f.png)

选择所有默认选项，直到到达主页。

**步骤 2** - 将 `Robotium jar` 文件复制到项目的 `Lib` 文件夹中。

![机器人 Jar 文件](img/ce2457e5e3716559765138450e3cfdbe.png)

**步骤 3** - 在 `src` 文件夹下的 `build.gradle` 文件中添加依赖项。

```
androidTestCompile 'com.jayway.android.robotium:robotium-solo-5.5.3'
```

**步骤 4** - 同步 `Gradle`。

![同步 Gradle](img/c68730d249578502358108dfe6aec4e1.png)

**步骤 5** - 创建测试类如下 -

```
package com.example;

import com.robotium.solo.Solo;
import android.test.ActivityInstrumentationTestCase2;
import android.widget.EditText;
import android.widget.TextView;

public class MyTestClass extends ActivityInstrumentationTestCase2<TestActivity>{

   private Solo solo;

   public MyTestClass() {
      super(TestActivity.class);
   }

   public void setUp() throws Exception {
      solo = new Solo(getInstrumentation(), getActivity());
   }

   public void testCase() throws Exception {
      String vResult="TestExample";
      EditText vEditText = (EditText) solo.getView(R.id.edit1);
      solo.clearEditText(vEditText);
      solo.enterText(vEditText,"TestExample");
      solo.clickOnButton("Submit");
      assertTrue(solo.searchText(vResult));
      TextView textField = (TextView) solo.getView(R.id.txt1);
      //Assert to verify result with visible value
      assertEquals(vResult, textField.getText().toString());
   }

   @Override
   public void tearDown() throws Exception {
      solo.finishOpenedActivities();
   }
}
```

**步骤 6** - 保存所有更改。确保不存在任何错误。

**步骤 7** - 现在，运行测试用例。如果测试用例成功，您应该看到以下输出！

![显示结果](img/0ed18bd23c0bfdf43e45ca9f4c9a4fd7.png)