# iOS - 通用应用程序

* * *

通用应用程序是在单个二进制文件中为 iPhone 和 iPad 设计的应用程序。通用应用程序允许代码重用和快速更新。

## 普遍应用——涉及的步骤

**步骤 1** - 创建一个简单的**基于视图的应用程序**。

**步骤 2** - 将文件名**ViewController.xib**文件更改为**ViewController_iPhone.xib**，如下所示，在右侧的文件检查器中。

![iOS教程](img/4193b8599c288b3921c427ec3828f9e6.png)

**步骤 3 - 选择文件→新建→文件...，然后选择****“用户界面”**小节并选择**查看**。点击下一步。

![iOS教程](img/a94d375442f479c60a00f7fb181b29eb.png)

**步骤 4** - 选择设备系列为**iPad**，然后单击下一步。

![iOS教程](img/eed1c856352d67ba5b8857257196e618.png)

**步骤 5** - 将文件保存为**ViewController_iPad.xib**并选择“创建”。

**步骤 6 - 在****ViewController_iPhone.xib**和**ViewController_iPad.xib**的屏幕中央添加标签。

**步骤 7** - 在**ViewController_iPad.xib**中，选择**身份检查器**并将自定义类设置为**ViewController**。

![iOS教程](img/058bf60891a1e7f7879e47b6edf48364.png)

**步骤 8** - 更新 AppDelegate.m 中的 application:DidFinishLaunching:withOptions 方法，如下所示 -

```
- (BOOL)application:(UIApplication *)application
   didFinishLaunchingWithOptions:(NSDictionary *)launchOptions {
   self.window = [[UIWindow alloc] initWithFrame:[[UIScreen 
   mainScreen] bounds]];

   // Override point for customization after application launch.
   if (UI_USER_INTERFACE_IDIOM() == UIUserInterfaceIdiomPhone) {
      self.viewController = [[ViewController alloc] 
      initWithNibName:@"ViewController_iPhone" bundle:nil];
   } else {
      self.viewController = [[ViewController alloc] initWithNibName:
      @"ViewController_iPad" bundle:nil];
   }
   self.window.rootViewController = self.viewController;
   [self.window makeKeyAndVisible];
   return YES;
}

```

**步骤 9** - 将项目摘要中的设备更新为**通用**，如下所示 -

![iOS教程](img/7e688d191cd91bef6b517668bcec0d62.png)

## 输出

当我们运行该应用程序时，我们将得到以下输出 -

![iOS教程](img/6db0524d4a98d22536e494411b07ce06.png)

当我们在 iPad 模拟器中运行该应用程序时，我们将得到以下输出 -

![iOS教程](img/43fb71f934b068b80dfeb8f01414eead.png)