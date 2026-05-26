# Espresso 测试框架 - 设置说明

在本章中，让我们了解如何安装 espresso 框架、配置它来编写 espresso 测试并在我们的 Android 应用程序中执行它。

## 先决条件

Espresso 是一个用户界面测试框架，用于使用 Android SDK 测试以 Java / Kotlin 语言开发的 Android 应用程序。因此，espresso 的唯一要求是使用 Java 或 Kotlin 中的 Android SDK 开发应用程序，建议使用最新的 Android Studio。

在我们开始使用 espresso 框架之前要正确配置的项目列表如下 -

*   安装最新的 Java JDK 并配置 `JAVA_HOME` 环境变量。
*   安装最新的 Android Studio（版本 3.2 或更高版本）。
*   使用 SDK Manager 安装最新的 Android SDK 并配置 `ANDROID_HOME` 环境变量。
*   安装最新的 Gradle Build Tool 并配置 `GRADLE_HOME` 环境变量。

## 配置 EspressoTesting 框架

最初，espresso 测试框架是作为 Android 支持库的一部分提供的。随后，Android 团队提供了新的 Android 库 AndroidX，并将最新的 espresso 测试框架开发移至该库中。espresso 测试框架的最新开发（Android 9.0，API 级别 28 或更高）将在 AndroidX 库中完成。

在项目中包含 espresso 测试框架就像将 espresso 测试框架设置为应用程序 gradle 文件 `app/build.gradle` 中的依赖项一样简单。完整的配置如下，

使用 Android 支持库，

```gradle
android {
   defaultConfig {
      testInstrumentationRunner "android.support.test.runner.AndroidJUnitRunner"
   }
}
dependencies {
   testImplementation 'junit:junit:4.12'
   androidTestImplementation 'com.android.support.test:runner:1.0.2'
   androidTestImplementation 'com.android.support.test.espresso:espressocore:3.0.2'
}
```

使用 AndroidX 库，

```gradle
android {
   defaultConfig {
      testInstrumentationRunner "androidx.test.runner.AndroidJUnitRunner"
   }
}
dependencies {
   testImplementation 'junit:junit:4.12'
   androidTestImplementation 'com.androidx.test:runner:1.0.2'
   androidTestImplementation 'com.androidx.espresso:espresso-core:3.0.2'
}
```

`android/defaultConfig` 中的 `testInstrumentationRunner` 设置 `AndroidJUnitRunner` 类来运行仪器测试。`dependencies` 中的第一行包含 JUnit 测试框架，`dependencies` 中的第二行包含用于运行测试用例的测试运行器库，最后 `dependencies` 中的第三行包含 espresso 测试框架。

默认情况下，Android Studio 在创建 Android 项目时将 espresso 测试框架（Android 支持库）设置为依赖项，Gradle 将从 Maven 存储库下载必要的库。让我们创建一个简单的 Hello world Android 应用程序并检查 espresso 测试框架是否配置正确。

创建新 Android 应用程序的步骤如下所述 -

*   启动 Android Studio。
*   选择 文件 → 新建 → 新建项目。
*   输入 应用程序 名称 (`HelloWorldApp`) 和公司域 (`espressosamples.tutorialspoint.com`)，然后单击 下一步。

![安卓应用](img/222e42da9930f172df80144ff107808b.png)

要创建 Android 项目，

*   选择最小 API 作为 API 15：Android 4.0.3 (IceCreamSandwich)，然后单击下一步。

![目标 Android 设备](img/0892b5838436d3ea14db06c404cf9667.png)

要定位 Android 设备，

*   选择 “清空活动”，然后单击 “下一步”。

![空活动](img/fab14aaca35c4a58abb8b97ec6ee6389.png)

要将活动添加到移动设备，

*   输入主要活动的名称，然后单击 “完成”。

![主要活动](img/0c7af90d2b3130dff3f22b42b4dc6617.png)

要配置活动，

*   创建新项目后，打开 `app/build.gradle` 文件并检查其内容。文件的内容指定如下，

```gradle
apply plugin: 'com.android.application'
android {
   compileSdkVersion 28
   defaultConfig {
      applicationId "com.tutorialspoint.espressosamples.helloworldapp"
      minSdkVersion 15
      targetSdkVersion 28
      versionCode 1
      versionName "1.0"
      testInstrumentationRunner "android.support.test.runner.AndroidJUnitRunner"
   }
   buildTypes {
      release {
         minifyEnabled false
         proguardFiles getDefaultProguardFile('proguard-android.txt'),    'proguard-rules.pro'
      }
   }
}
dependencies {
   implementation fileTree(dir: 'libs', include: ['*.jar'])
   implementation 'com.android.support:appcompat-v7:28.0.0'
   implementation 'com.android.support.constraint:constraint-layout:1.1.3'
   testImplementation 'junit:junit:4.12'
   androidTestImplementation 'com.android.support.test:runner:1.0.2'
   androidTestImplementation 'com.android.support.test.espresso:espressocore:3.0.2'
}
```

最后一行指定 espresso 测试框架依赖项。默认情况下，配置 Android 支持库。我们可以通过单击菜单中的 “重构” → “迁移 到 AndroidX” 来重新配置应用程序以使用 AndroidX 库。

![Espresso 测试框架](img/9ec44c06c2ea49dabcbcb09a8ba4581b.png)

要迁移到 AndroidX，

*   现在，`app/build.gradle` 的更改如下所示，

```gradle
apply plugin: 'com.android.application'
android {
   compileSdkVersion 28
   defaultConfig {
      applicationId "com.tutorialspoint.espressosamples.helloworldapp"
      minSdkVersion 15
      targetSdkVersion 28
      versionCode 1
      versionName "1.0"
      testInstrumentationRunner "androidx.test.runner.AndroidJUnitRunner"
   }
   buildTypes {
      release {
         minifyEnabled false
         proguardFiles getDefaultProguardFile('proguard-android.txt'), 'proguard-rules.pro'
      }
   }
}
dependencies {
   implementation fileTree(dir: 'libs', include: ['*.jar'])
   implementation 'androidx.appcompat:appcompat:1.1.0-alpha01'
   implementation 'androidx.constraintlayout:constraintlayout:2.0.0-alpha3'
   testImplementation 'junit:junit:4.12'
   androidTestImplementation 'androidx.test:runner:1.1.1'
   androidTestImplementation 'androidx.test.espresso:espresso-core:3.1.1'
}
```

现在，最后一行包含来自 AndroidX 库的 espresso 测试框架。

## 设备设置

测试时，建议关闭用于测试的 Android 设备上的动画。这将减少检查空闲资源时的混乱。

让我们看看如何在 Android 设备上禁用动画 – （设置 → 开发者选项），

*   窗口动画比例
*   过渡动画比例
*   动画师持续时间尺度

如果 “设置” 屏幕中没有提供 “开发者选项” 菜单，请多次单击 “关于手机” 选项中的可用 版本号。这将启用 “开发人员选项” 菜单。