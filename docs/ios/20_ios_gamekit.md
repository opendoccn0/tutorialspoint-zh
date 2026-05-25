# iOS - 游戏套件

* * *

Gamekit 是一个为 iOS 应用程序提供排行榜、成就和更多功能的框架。在本教程中，我们将解释添加排行榜和更新分数所涉及的步骤。

## 涉及的步骤

**步骤 1** - 在 iTunes 连接中，确保您拥有**唯一的应用程序 ID ，并且当我们使用****捆绑包 ID**创建应用程序更新时，并使用相应的配置文件在 Xcode 中进行代码签名。

**步骤 2** - 创建新应用程序并更新应用程序信息。您可以在苹果添加新应用程序文档中了解更多相关信息。

**步骤 3 - 在应用程序页面的****“管理游戏中心”**中设置排行榜，其中添加单个排行榜并提供**排行榜 ID**和分数类型。这里我们将排行榜ID指定为tutorialsPoint。

**步骤 4** - 接下来的步骤与处理代码和为我们的应用程序创建 UI 相关。

**步骤 5** - 创建一个**单一视图应用程序**并输入**捆绑标识符是****iTunes connect**中指定的标识符。

**步骤 6** - 更新 ViewController.xib，如下所示 -

![iOS教程](img/2fad8cb17e30d66d767ac8692c7260f3.png)

**步骤 7** - 选择您的项目文件，然后选择**目标**，然后添加**GameKit.framework**。

**步骤 8** -为我们添加的按钮创建**IBActions 。**

**步骤 9** - 更新**ViewController.h**文件如下 -

```
#import <UIKit/UIKit.h>
#import <GameKit/GameKit.h>

@interface ViewController : UIViewController
<GKLeaderboardViewControllerDelegate>

-(IBAction)updateScore:(id)sender;
-(IBAction)showLeaderBoard:(id)sender;

@end

```

**步骤 10** - 更新**ViewController.m**如下 -

```
#import "ViewController.h"

@interface ViewController ()
@end

@implementation ViewController

- (void)viewDidLoad {
   [super viewDidLoad];
   if([GKLocalPlayer localPlayer].authenticated == NO) {
      [[GKLocalPlayer localPlayer] 
      authenticateWithCompletionHandler:^(NSError *error) {
         NSLog(@"Error%@",error);
      }];
   }    
}

- (void)didReceiveMemoryWarning {
   [super didReceiveMemoryWarning];
   // Dispose of any resources that can be recreated.
}

- (void) updateScore: (int64_t) score 
   forLeaderboardID: (NSString*) category {
   GKScore *scoreObj = [[GKScore alloc]
   initWithCategory:category];
   scoreObj.value = score;
   scoreObj.context = 0;

   [scoreObj reportScoreWithCompletionHandler:^(NSError *error) {
      // Completion code can be added here
      UIAlertView *alert = [[UIAlertView alloc]
      initWithTitle:nil message:@"Score Updated Succesfully" 
      delegate:self cancelButtonTitle:@"Ok" otherButtonTitles: nil];
      [alert show];
   }];
}

-(IBAction)updateScore:(id)sender {
   [self updateScore:200 forLeaderboardID:@"tutorialsPoint"];
}

-(IBAction)showLeaderBoard:(id)sender {
   GKLeaderboardViewController *leaderboardViewController =
   [[GKLeaderboardViewController alloc] init];
   leaderboardViewController.leaderboardDelegate = self;
   [self presentModalViewController:
   leaderboardViewController animated:YES];
}

#pragma mark - Gamekit delegates
- (void)leaderboardViewControllerDidFinish:
(GKLeaderboardViewController *)viewController {
   [self dismissModalViewControllerAnimated:YES];
}
@end

```

## 输出

当我们运行该应用程序时，我们将得到以下输出 -

![iOS教程](img/93461b8798ca3f9bd665c38963471de7.png)

当我们单击“显示排行榜”时，我们将看到类似于以下内容的屏幕 -

![iOS教程](img/51a9a4bd94510aa4d3b093e5dc52c3ca.png)

当我们点击“更新分数”时，分数将更新到我们的排行榜，我们将收到如下所示的警报 -

![iOS教程](img/a33fc72d1140da7459101359d8a97182.png)