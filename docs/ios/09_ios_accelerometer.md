# iOS - 加速度计

* * *

加速度计用于检测设备在x、y、z三个方向上的位置变化。我们可以知道设备当前相对于地面的位置。为了测试这个示例，您需要在**设备**上运行它，并且在模拟器上不起作用。

## 加速度计 – 涉及的步骤

**步骤 1** - 创建一个简单的**基于视图的应用程序**。

**步骤 2 - 在****ViewController.xib**中添加三个标签并创建 ibOutlet，将它们命名为 xlabel、ylabel 和 zlabel。

**步骤 3** - 更新 ViewController.h 如下 -

```
#import <UIKit/UIKit.h>

@interface ViewController : UIViewController<UIAccelerometerDelegate> {
   IBOutlet UILabel *xlabel;
   IBOutlet UILabel *ylabel;
   IBOutlet UILabel *zlabel;
}
@end

```

**步骤 4** - 更新**ViewController.m**如下 -

```
#import "ViewController.h"

@interface ViewController ()
@end

@implementation ViewController

- (void)viewDidLoad {
   [super viewDidLoad];
   [[UIAccelerometer sharedAccelerometer]setDelegate:self];
   //Do any additional setup after loading the view,typically from a nib
}

- (void)didReceiveMemoryWarning {
   [super didReceiveMemoryWarning];
   // Dispose of any resources that can be recreated.
}

- (void)accelerometer:(UIAccelerometer *)accelerometer didAccelerate:
   (UIAcceleration *)acceleration {
   [xlabel setText:[NSString stringWithFormat:@"%f",acceleration.x]];
   [ylabel setText:[NSString stringWithFormat:@"%f",acceleration.y]];
   [zlabel setText:[NSString stringWithFormat:@"%f",acceleration.z]];
}
@end

```

## 输出

**当我们在iPhone**设备中运行该应用程序时，我们将得到以下输出 -

![iOS教程](img/01038391033a4266a3f35404ecb33ec7.png)