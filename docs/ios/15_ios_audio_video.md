# iOS - 音频和视频

* * *

音频和视频在最新的设备中非常常见。iOS 中分别通过**AVFoundation.framework**和**MediaPlayer.framework**对其进行支持。

## 涉及的步骤

**步骤 1** - 创建一个简单的**基于视图的应用程序**。

**步骤 2** - 选择您的项目文件，选择目标，然后我们应该添加**AVFoundation.framework**和**MediaPlayer.framework**。

**步骤 3** - 在 ViewController.xib 中添加两个按钮，并分别创建一个用于播放音频和视频的操作。

**步骤 4** - 更新**ViewController.h**如下 -

```
#import <UIKit/UIKit.h>
#import <AVFoundation/AVFoundation.h>
#import <MediaPlayer/MediaPlayer.h>

@interface ViewController : UIViewController {
   AVAudioPlayer *audioPlayer;
   MPMoviePlayerViewController *moviePlayer;
}
-(IBAction)playAudio:(id)sender;
-(IBAction)playVideo:(id)sender;
@end

```

**步骤 5** - 更新**ViewController.m**如下 -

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

-(IBAction)playAudio:(id)sender {
   NSString *path = [[NSBundle mainBundle]
   pathForResource:@"audioTest" ofType:@"mp3"];
   audioPlayer = [[AVAudioPlayer alloc]initWithContentsOfURL:
   [NSURL fileURLWithPath:path] error:NULL];
   [audioPlayer play];
}

-(IBAction)playVideo:(id)sender {
   NSString *path = [[NSBundle mainBundle]pathForResource:
   @"videoTest" ofType:@"mov"];
   moviePlayer = [[MPMoviePlayerViewController 
   alloc]initWithContentURL:[NSURL fileURLWithPath:path]];
   [self presentModalViewController:moviePlayer animated:NO];
}
@end

```

## 笔记

我们需要添加音频和视频文件以确保获得预期的输出。

## 输出

当我们运行该应用程序时，我们将得到以下输出 -

![iOS教程](img/023ff0be6283b428efd414bc081ace8f.png)

当我们点击播放视频时，我们将得到如下所示的输出 -

![iOS教程](img/cb4be4c067d2c5266abcf45f075257b2.png)

当我们点击播放音频时，您将听到音频。