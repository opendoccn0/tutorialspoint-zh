# iOS - 应用内购买

* * *

应用内购买用于购买与应用程序相关的附加内容或升级功能。

## 涉及的步骤

**步骤 1** - 在 iTunes 连接中，确保您拥有**唯一的应用程序 ID ，并且当我们使用****捆绑包 ID**创建应用程序更新时，并使用相应的配置文件在 Xcode 中进行代码签名。

**步骤 2** - 创建新应用程序并更新应用程序信息。您可以在苹果的**添加新应用程序**文档中了解更多相关信息。

**步骤 3** - 在应用程序页面的**管理应用内购买**中添加新产品以进行应用内购买。

**步骤 4** - 确保为您的申请设置银行详细信息。需要进行设置才能使**应用内购买**发挥作用。另外，使用应用程序的 iTunes 连接页面中的**“管理用户”**选项创建一个测试用户帐户。

**步骤 5** - 接下来的步骤与处理代码和为应用内购买创建 UI 相关。

**步骤 6** - 创建一个**单一视图应用程序**并输入捆绑标识符是 iTunes 连接中指定的标识符。

**步骤 7** - 更新**ViewController.xib**如下所示 -

![iOS教程](img/e654b27a3456d0a5c378571624004084.png)

**步骤 8** -为三个标签和按钮创建**IBOutlet ，分别将它们命名为productTitleLabel、productDescriptionLabel、productPriceLabel 和purchaseButton。**

**步骤 9** - 选择您的项目文件，然后选择目标，然后添加**StoreKit.framework**。

**步骤 10** - 更新**ViewController.h**如下 -

```
#import <UIKit/UIKit.h>
#import <StoreKit/StoreKit.h>

@interface ViewController : UIViewController<
SKProductsRequestDelegate,SKPaymentTransactionObserver> {
   SKProductsRequest *productsRequest;
   NSArray *validProducts;
   UIActivityIndicatorView *activityIndicatorView;
   IBOutlet UILabel *productTitleLabel;
   IBOutlet UILabel *productDescriptionLabel;
   IBOutlet UILabel *productPriceLabel;
   IBOutlet UIButton *purchaseButton;
}

- (void)fetchAvailableProducts;
- (BOOL)canMakePurchases;
- (void)purchaseMyProduct:(SKProduct*)product;
- (IBAction)purchase:(id)sender;

@end

```

**步骤 11** - 更新**ViewController.m**如下 -

```
#import "ViewController.h"
#define kTutorialPointProductID 
@"com.tutorialPoints.testApp.testProduct"

@interface ViewController ()
@end

@implementation ViewController

- (void)viewDidLoad {
   [super viewDidLoad];

   // Adding activity indicator
   activityIndicatorView = [[UIActivityIndicatorView alloc]
   initWithActivityIndicatorStyle:UIActivityIndicatorViewStyleWhiteLarge];
   activityIndicatorView.center = self.view.center;
   [activityIndicatorView hidesWhenStopped];
   [self.view addSubview:activityIndicatorView];
   [activityIndicatorView startAnimating];

   //Hide purchase button initially
   purchaseButton.hidden = YES;
   [self fetchAvailableProducts];
}

- (void)didReceiveMemoryWarning {
   [super didReceiveMemoryWarning];
   // Dispose of any resources that can be recreated.
}

-(void)fetchAvailableProducts {
   NSSet *productIdentifiers = [NSSet 
   setWithObjects:kTutorialPointProductID,nil];
   productsRequest = [[SKProductsRequest alloc] 
   initWithProductIdentifiers:productIdentifiers];
   productsRequest.delegate = self;
   [productsRequest start];
}

- (BOOL)canMakePurchases {
   return [SKPaymentQueue canMakePayments];
}

- (void)purchaseMyProduct:(SKProduct*)product {
   if ([self canMakePurchases]) {
      SKPayment *payment = [SKPayment paymentWithProduct:product];
      [[SKPaymentQueue defaultQueue] addTransactionObserver:self];
      [[SKPaymentQueue defaultQueue] addPayment:payment];
   } else {
      UIAlertView *alertView = [[UIAlertView alloc]initWithTitle:
      @"Purchases are disabled in your device" message:nil delegate:
      self cancelButtonTitle:@"Ok" otherButtonTitles: nil];
      [alertView show];
   }
}
-(IBAction)purchase:(id)sender {
   [self purchaseMyProduct:[validProducts objectAtIndex:0]];
   purchaseButton.enabled = NO; 
}

#pragma mark StoreKit Delegate

-(void)paymentQueue:(SKPaymentQueue *)queue 
updatedTransactions:(NSArray *)transactions {
   for (SKPaymentTransaction *transaction in transactions) {
      switch (transaction.transactionState) {
         case SKPaymentTransactionStatePurchasing:
            NSLog(@"Purchasing");
         break;

         case SKPaymentTransactionStatePurchased:
            if ([transaction.payment.productIdentifier 
            isEqualToString:kTutorialPointProductID]) {
               NSLog(@"Purchased ");
               UIAlertView *alertView = [[UIAlertView alloc]initWithTitle:
               @"Purchase is completed succesfully" message:nil delegate:
               self cancelButtonTitle:@"Ok" otherButtonTitles: nil];
               [alertView show];
            }
            [[SKPaymentQueue defaultQueue] finishTransaction:transaction];
         break;

         case SKPaymentTransactionStateRestored:
            NSLog(@"Restored ");
            [[SKPaymentQueue defaultQueue] finishTransaction:transaction];
         break;

         case SKPaymentTransactionStateFailed:
            NSLog(@"Purchase failed ");
         break
         default:
         break;
      }
   }
}

-(void)productsRequest:(SKProductsRequest *)request 
didReceiveResponse:(SKProductsResponse *)response {
   SKProduct *validProduct = nil;
   int count = [response.products count];

   if (count>0) {
      validProducts = response.products;
      validProduct = [response.products objectAtIndex:0];

      if ([validProduct.productIdentifier 
         isEqualToString:kTutorialPointProductID]) {
         [productTitleLabel setText:[NSString stringWithFormat:
            @"Product Title: %@",validProduct.localizedTitle]];
         [productDescriptionLabel setText:[NSString stringWithFormat:
            @"Product Desc: %@",validProduct.localizedDescription]];
         [productPriceLabel setText:[NSString stringWithFormat:
            @"Product Price: %@",validProduct.price]];
      }
   } else {
      UIAlertView *tmp = [[UIAlertView alloc]
         initWithTitle:@"Not Available"
         message:@"No products to purchase"
         delegate:self
         cancelButtonTitle:nil
         otherButtonTitles:@"Ok", nil];
         [tmp show];
   }

   [activityIndicatorView stopAnimating];
   purchaseButton.hidden = NO;
}
@end

```

## 笔记

您必须将 kTutorialPointProductID 更新为您为应用内购买创建的 ProductID。您可以通过更新 fetchAvailableProducts 中的productIdentifiers 的 NSSet 来添加多个产品。同样，处理您添加的产品 ID 的购买相关操作。

## 输出

当我们运行该应用程序时，我们将得到以下输出 -

![iOS教程](img/02eb689615f693d0638b7c8dac5c1ae3.png)

确保您已在设置屏幕中注销帐户。单击“开始购买”后，选择“使用现有 Apple ID”。输入您的有效测试帐户用户名和密码。几秒钟后您将看到以下警报。

![iOS教程](img/8ed190d2c30be30e999b1126d2072f42.png)

成功购买产品后，您将收到以下提醒。您可以在我们显示此警报的地方查看用于更新应用程序功能的相关代码。

![iOS教程](img/6f54d3914fa23ee6187946c51984b7ea.png)