# iOS - 故事板

* * *

Storyboards是在iOS 5中引入的。当我们使用storyboards时，我们的部署目标应该是5.0或更高版本。Storyboard 帮助我们创建应用程序的所有屏幕，并在一个接口 MainStoryboard.storyboard 下互连屏幕。它还有助于减少推送/呈现视图控制器的编码。

## 涉及的步骤

**步骤 1** - 创建一个**单一视图应用程序**，并确保在创建应用程序时选择**故事板复选框。**

**步骤 2** - 选择**MainStoryboard.storyboard**，您可以在其中找到单视图控制器。添加另一个视图控制器并更新视图控制器，如下所示。

![iOS教程](img/d674c2639895200c09c48e5557165ebe.png)

**步骤 3** - 现在让我们连接两个视图控制器。右键单击“显示模式”按钮并将其拖动到左侧视图控制器中的右侧视图控制器，如下所示。

![iOS教程](img/1e145a1a7e171b72028f8eb030500c6d.png)

**步骤 4** - 从显示的三个选项中选择模态，如下所示。

![iOS教程](img/53bfe4d584ce769e3c757f4aa96f218e.png)

**步骤 5** - 更新**ViewController.h**如下 -

```
#import <UIKit/UIKit.h>

@interface ViewController : UIViewController

-(IBAction)done:(UIStoryboardSegue *)seque;

@end

```

**步骤 6** - 更新**ViewController.m**如下 -

```
#import "ViewController.h"

@interface ViewController ()
@end

@implementation ViewController

- (void)viewDidLoad {
   [super viewDidLoad];	
}

- (void)didReceiveMemoryWarning {
   [super didReceiveMemoryWarning];
   // Dispose of any resources that can be recreated.
}

-(IBAction)done:(UIStoryboardSegue *)seque {
   [self.navigationController popViewControllerAnimated:YES];
}

@end

```

**步骤 7** - 选择 MainStoryboard.storyboard 并右键单击右侧视图控制器中的退出按钮，选择完成并与后退按钮连接，如下所示。

![iOS教程](img/ebcb5acee8a4de0429c10dc98f8621b3.png)

## 输出

**当我们在iPhone**设备中运行该应用程序时，我们将得到以下输出 -

![iOS教程](img/3865dd0ef737e7d16751d93e7d39311d.png)

当我们选择“显示模式”时，我们将得到以下输出 -

![iOS教程](img/0169cdbf2ec4ffd80253df988c30518d.png)