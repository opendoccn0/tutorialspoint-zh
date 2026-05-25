# iOS - 代表

* * *

## 代表示例

假设对象 A 调用对象 B 来执行操作。一旦操作完成，对象 A 应该知道 B 已完成任务并采取必要的操作。这是在代表的帮助下实现的。

上面例子中的关键概念是 -

*   A是B的委托对象。

*   B 将拥有 A 的引用。

*   A 将实现 B 的委托方法。

*   B将通过委托方法通知A。

## 创建委托的步骤

**步骤 1** - 首先，创建一个单一视图应用程序。

**步骤 2** - 然后选择文件 → 新建 → 文件...

![iOS教程](img/038f973a68e9c596c50055524bde222d.png)

**步骤 3** - 然后选择 Objective C Class 并单击 Next。

**步骤 4** - 为该类命名，例如 SampleProtocol，其子类为 NSObject，如下所示。

![iOS教程](img/a2fe7322d4429c1047ed2ff70b53764b.png)

**步骤 5** - 然后选择创建。

**步骤 6** - 将协议添加到 SampleProtocol.h 文件，更新后的代码如下 -

```
#import <Foundation/Foundation.h>

// Protocol definition starts here 
@protocol SampleProtocolDelegate <NSObject>
@required
- (void) processCompleted;
@end

// Protocol Definition ends here
@interface SampleProtocol : NSObject {
   // Delegate to respond back
   id <SampleProtocolDelegate> _delegate; 
}
@property (nonatomic,strong) id delegate;

-(void)startSampleProcess; // Instance method
@end

```

**步骤 7** - 通过更新 SampleProtocol.m 文件来实现实例方法，如下所示。

```
#import "SampleProtocol.h"

@implementation SampleProtocol

-(void)startSampleProcess {
   [NSTimer scheduledTimerWithTimeInterval:3.0 target:self.delegate 
	selector:@selector(processCompleted) userInfo:nil repeats:NO];
}
@end

```

**步骤 8** - 通过将标签从对象库拖动到 UIView 中，在 ViewController.xib 中添加 UILabel，如下所示。

![iOS教程](img/191556adbd048952e4a3d4b0be4970c0.png)

**步骤 9** - 为标签创建一个 IBOutlet 并将其命名为 myLabel 并按如下方式更新代码以采用 ViewController.h 中的 SampleProtocolDelegate。

```
#import <UIKit/UIKit.h>
#import "SampleProtocol.h"

@interface ViewController : UIViewController<SampleProtocolDelegate> {
   IBOutlet UILabel *myLabel;
}
@end

```

**步骤10**实现委托方法，创建SampleProtocol对象并调用startSampleProcess方法。更新后的 ViewController.m 文件如下 -

```
#import "ViewController.h"

@interface ViewController ()

@end

@implementation ViewController

- (void)viewDidLoad {
   [super viewDidLoad];
   SampleProtocol *sampleProtocol = [[SampleProtocol alloc]init];
   sampleProtocol.delegate = self;
   [myLabel setText:@"Processing..."];
   [sampleProtocol startSampleProcess];
   // Do any additional setup after loading the view, typically from a nib.
}

- (void)didReceiveMemoryWarning {
   [super didReceiveMemoryWarning];
   // Dispose of any resources that can be recreated.
}

#pragma mark - Sample protocol delegate
-(void)processCompleted {
   [myLabel setText:@"Process Completed"];
}
@end

```

**步骤 11**我们将看到如下输出。最初，标签显示“处理...”，一旦 SampleProtocol 对象调用委托方法，该标签就会更新。

![iOS教程](img/22011a49f3aa0aa99289e9d25d265a9c.png)