# Cloudrail - 安卓

* * *

本节介绍如何使用CloudRail的Android SDK。

## 设置

最简单的安装方法是通过 Maven。如果您将 Android Studio 与 Gradle 一起使用，则只需将以下内容添加到您的**build.gradle 文件**中即可：

```
dependencies {
   compile 'com.cloudrail:cloudrail-si-android:2.8.1
}

```

## 用法

以下示例演示如何创建新文件夹并将文件从 Android 应用程序的资产上传到任何云存储提供商上新创建的文件夹。

```
java
CloudRail.setAppKey("[CloudRail License Key]");

// CloudStorage cs = new Box(context, "[clientIdentifier]", "[clientSecret]");
// CloudStorage cs = new OneDrive(context, "[clientIdentifier]", "[clientSecret]");
// CloudStorage cs = new GoogleDrive(context, "[clientIdentifier]", "[clientSecret]");
CloudStorage cs = new Dropbox(context, "[clientIdentifier]", "[clientSecret]");

new Thread() {
   @Override
   public void run() {
      cs.createFolder("/TestFolder"); // <---
      InputStream stream = null;

      try {
         AssetManager assetManager = getAssets();
         stream = assetManager.open("UserData.csv");
         long size = assetManager.openFd("UserData.csv").getLength();
         cs.upload("/TestFolder/Data.csv", stream, size, false); // <---
      } catch (Exception e) {
         // TODO: handle error
      } finally {
         // TODO: close stream
      }
   }
}.start();

```