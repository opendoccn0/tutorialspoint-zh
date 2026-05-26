# Ionic - Javascript 模态

当 Ionic 模式被激活时，内容窗格将出现在常规内容的顶部。模态基本上是更大的弹出窗口，具有更多功能。默认情况下，模态将覆盖整个屏幕，但可以按照您想要的方式进行优化。

## 使用模态

在 Ionic 中实现模态有两种方法。一种方法是添加单独的模板，另一种方法是将其添加到常规 HTML 文件顶部的`脚本`标记内。我们需要做的第一件事是使用角度依赖注入将模态连接到控制器。然后我们需要创建一个模态。我们将传递范围并将动画添加到我们的模态中。

之后，我们将创建打开、关闭、销毁模态的函数。最后两个函数放置在我们可以编写隐藏或删除模式时将触发的代码的位置。如果您不想触发任何功能，当模态被删除或隐藏时，您可以删除最后两个功能。

### 控制器代码

```javascript
.controller('MyController', function($scope, $ionicModal) {
   $ionicModal.fromTemplateUrl('my-modal.html', {
      scope: $scope,
      animation: 'slide-in-up'
   }).then(function(modal) {
      $scope.modal = modal;
   });

   $scope.openModal = function() {
      $scope.modal.show();
   };

   $scope.closeModal = function() {
      $scope.modal.hide();
   };

   //Cleanup the modal when we're done with it!
   $scope.$on('$destroy', function() {
      $scope.modal.remove();
   });

   // Execute action on hide modal
   $scope.$on('modal.hidden', function() {
      // Execute action
   });

   // Execute action on remove modal
   $scope.$on('modal.removed', function() {
      // Execute action
   });
});
```

### HTML 代码

```html
<script id = "my-modal.html" type = "text/ng-template">
   <ion-modal-view>
      <ion-header-bar>
         <h1 class = "title">Modal Title</h1>
      </ion-header-bar>

      <ion-content>
         <button class = "button icon icon-left ion-ios-close-outline"
            ng-click = "closeModal()">Close Modal</button>
      </ion-content>
   </ion-modal-view>
</script>
```

我们在上一个示例中展示的方式是在某些现有 HTML 文件中将`脚本`标记用作模式的容器。

**第二种方法是在`templates`文件夹中创建一个新的模板文件。我们将使用与上一个示例相同的代码，但我们将删除`脚本`标签，并且还需要更改控制器中的`fromTemplateUrl`以将模态与新创建的模板连接。**

### 控制器代码

```javascript
.controller('MyController', function($scope, $ionicModal) {
   $ionicModal.fromTemplateUrl('templates/modal-template.html', {
      scope: $scope,
      animation: 'slide-in-up',
   }).then(function(modal) {
      $scope.modal = modal;
   });

   $scope.openModal = function() {
      $scope.modal.show();
   };

   $scope.closeModal = function() {
      $scope.modal.hide();
   };

   //Cleanup the modal when we're done with it!
   $scope.$on('$destroy', function() {
      $scope.modal.remove();
   });

   // Execute action on hide modal
   $scope.$on('modal.hidden', function() {
      // Execute action
   });

   // Execute action on remove modal
   $scope.$on('modal.removed', function() {
      // Execute action
   });
});
```

### HTML 代码

```html
<ion-modal-view>
   <ion-header-bar>
      <h1 class = "title">Modal Title</h1>
   </ion-header-bar>

   <ion-content>
      <button class = "button icon icon-left ion-ios-close-outline"
         ng-click = "closeModal()">Close Modal</button>
   </ion-content>
</ion-modal-view>
```

使用 Ionic 模式的第三种方法是内联插入 HTML。我们将使用`fromTemplate`函数而不是`fromTemplateUrl`。

### 控制器代码

```javascript
.controller('MyController', function($scope, $ionicModal) {
   $scope.modal = $ionicModal.fromTemplate( '<ion-modal-view>' +
      ' <ion-header-bar>' +
         '<h1 class = "title">Modal Title</h1>' +
      '</ion-header-bar>' +

      '<ion-content>'+
         '<button class = "button icon icon-left ion-ios-close-outline" ng-click = "closeModal()">Close Modal</button>' +
      '</ion-content>' +

   '</ion-modal-view>', {
      scope: $scope,
      animation: 'slide-in-up'
   })

   $scope.openModal = function() {
      $scope.modal.show();
   };

   $scope.closeModal = function() {
      $scope.modal.hide();
   };

   //Cleanup the modal when we're done with it!
   $scope.$on('$destroy', function() {
      $scope.modal.remove();
   });

   // Execute action on hide modal
   $scope.$on('modal.hidden', function() {
      // Execute action
   });

   // Execute action on remove modal
   $scope.$on('modal.removed', function() {
      // Execute action
   });
});
```

所有三个示例都具有相同的效果。我们将创建一个按钮来触发`$ionicModal.show()`打开模式。

### HTML 代码

```html
<button class = "button" ng-click = "openModal()"></button>
```

当我们打开模态时，它将包含一个用于关闭它的按钮。我们在 HTML 模板中创建了这个按钮。

![离子模态](img/ea38bd3e696782f07db6b703b2bd4043.png)

还有其他模式优化选项。我们已经展示了如何使用`范围`和`动画`。下表显示了其他选项。

| 选项 | 类型 | 细节 |
| --- | --- | --- |
| 焦点第一输入 | 布尔值 | 它将自动聚焦模式的第一个输入。 |
| 背景点击关闭 | 布尔值 | 当点击背景时，它将启用关闭模式。默认值为 true。 |
| 硬件后退按钮关闭 | 布尔值 | 单击硬件后退按钮时，它将启用关闭模式。默认值为 true。 |