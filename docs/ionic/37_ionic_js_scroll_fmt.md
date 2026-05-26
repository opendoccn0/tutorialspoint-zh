# Ionic - JavaScript 滚动

在 ionic 应用程序中用于滚动操作的元素称为 `` `ion-scroll` ``。

## 使用滚动

以下代码片段将创建可滚动容器并调整滚动模式。首先，我们将创建 HTML 元素并向其添加属性。我们将添加 `direction="xy"` 以允许滚动到每一侧。我们还将设置滚动元素的宽度和高度。

### HTML 代码

```html
<ion-scroll zooming = "true" direction = "xy" style = "width: 320px; height: 500px">
   <div class = "scroll-container"></div>
</ion-scroll>
```

接下来，我们将世界地图的图像添加到我们在 `` `ion-scroll` `` 内创建的 `` `div` `` 元素，并设置其宽度和高度。

### CSS 代码

```css
.scroll-container {
   width: 2600px;
   height: 1000px;
   background: url('../img/world-map.png') no-repeat
}
```

当我们运行我们的应用程序时，我们可以向各个方向滚动地图。以下示例显示了地图的北美部分。

![Ionic Javascript 滚动开始](img/e76d4a3de3827888bb0cc1f4c13a2131.png)

我们可以将此地图滚动到我们想要的任何部分。让我们滚动它以显示亚洲。

![Ionic Javascript 滚动结束](img/13696c940faaffe76fa00898dea746e6.png)

还有其他属性可以应用于 `` `ion-scroll` ``。您可以在下表中查看它们。

### 滚动属性

| 属性 | 类型 | 细节 |
| --- | --- | --- |
| `direction` | `string` | 滚动的可能方向。默认值为 `y` |
| `delegate-handle` | `string` | 用于 `` `$ionicScrollDelegate` `` 的滚动识别。 |
| `locking` | `boolean` | 用于一次锁定一个方向的滚动。默认值为 `true`。 |
| `paging` | `boolean` | 用于确定分页是否与滚动一起使用。 |
| `on-refresh` | `expression` | 调用拉动刷新。 |
| `on-scroll` | `expression` | 滚动时调用。 |
| `scrollbar-x` | `boolean` | 是否应该显示水平滚动条。默认值为 `true`。 |
| `scrollbar-y` | `string` | 是否应该显示垂直滚动条。默认值为 `true`。 |
| `zooming` | `boolean` | 用于应用捏合缩放。 |
| `min-zoom` | `integer` | 最小缩放值。 |
| `max-zoom` | `integer` | 最大缩放值。 |
| `bounce` | `boolean` | 用于启用弹跳。iOS 上的默认值为 `true`，Android 上的默认值为 `false`。 |

## 无限滚动

无限滚动用于在滚动经过页面底部时触发某些行为。以下示例展示了其工作原理。在我们的控制器中，我们创建了一个用于将项目添加到列表的函数。当滚动经过最后加载的元素的 10% 时，将添加这些项目。这将持续到我们加载了 30 个元素为止。每次加载完成时，`` `on-infinite` `` 都会广播 `` `scroll.infiniteScrollComplete` `` 事件。

### HTML 代码

```html
<ion-list>
   <ion-item ng-repeat = "item in items" item = "item">Item {{ item.id }}</ion-item>
</ion-list>

<ion-infinite-scroll ng-if = "!noMoreItemsAvailable" on-infinite = "loadMore()" 
   distance = "10%"></ion-infinite-scroll>
```

### 控制器代码

```javascript
.controller('MyCtrl', function($scope) {
   $scope.items = [];
   $scope.noMoreItemsAvailable = false;

   $scope.loadMore = function() {
      $scope.items.push({ id: $scope.items.length}); 

      if ($scope.items.length == 30) {
         $scope.noMoreItemsAvailable = true;
      }

      $scope.$broadcast('scroll.infiniteScrollComplete');
   };
})
```

其他属性也可以与 `` `ion-infinite-scroll` `` 一起使用。下表列出了其中一些。

### 无限滚动属性

| 属性 | 类型 | 细节 |
| --- | --- | --- |
| `on-infinite` | `expression` | 滚动到底部时应该调用什么。 |
| `distance` | `string` | 触发无限表达所需的距底部的距离。 |
| `spinner` | `string` | 加载时应显示什么微调器 |
| `immediate-check` | `boolean` | 加载屏幕时是否应该调用 `` `on-infinite` `` |

## 滚动委托

Ionic 提供了委托来完全控制滚动元素。可以通过向控制器注入 `` `$ionicScrollDelegate` `` 服务来使用它，然后使用它提供的方法。

以下示例显示了包含 20 个对象的可滚动列表。

### HTML 代码

```html
<div class = "list">
   <div class = "item">Item 1</div>
   <div class = "item">Item 2</div>
   <div class = "item">Item 3</div>
   <div class = "item">Item 4</div>
   <div class = "item">Item 5</div>
   <div class = "item">Item 6</div>
   <div class = "item">Item 7</div>
   <div class = "item">Item 8</div>
   <div class = "item">Item 9</div>
   <div class = "item">Item 10</div>
   <div class = "item">Item 11</div>
   <div class = "item">Item 12</div>
   <div class = "item">Item 13</div>
   <div class = "item">Item 14</div>
   <div class = "item">Item 15</div>
   <div class = "item">Item 16</div>
   <div class = "item">Item 17</div>
   <div class = "item">Item 18</div>
   <div class = "item">Item 19</div>
   <div class = "item">Item 20</div>
</div>

<button class = "button" ng-click = "scrollTop()">Scroll to Top!</button>
```

### 控制器代码

```javascript
.controller('DashCtrl', function($scope, $ionicScrollDelegate) {

   $scope.scrollTop = function() {
      $ionicScrollDelegate.scrollTop();
   };
})
```

上面的代码将产生以下屏幕 -

![Ionic Javascript 滚动底部](img/8852d0ea4eda1dc3fd465f83c519faaa.png)

当我们点击按钮时，滚动条将移动到顶部。

![Ionic Javascript 滚动顶部](img/2e509e096080659b9e44857600e99a16.png)

现在，我们将介绍所有 `` `$ionicScrollDelegate` `` 方法。

### 委托方法

| 方法 | 参数 | 类型 | 细节 |
| --- | --- | --- | --- |
| `scrollTop(shouldAnimate)` | `shouldAnimate` | `boolean` | 滚动应该是动画的。 |
| `scrollBottom(shouldAnimate)` | `shouldAnimate` | `boolean` | 滚动应该是动画的。 |
| `scrollTo(left, top, shouldAnimate)` | `left`, `top`, `shouldAnimate` | `number`, `number`, `integer` | 前两个参数确定 x 轴和 y 轴偏移的值。 |
| `scrollBy(left, top, shouldAnimate)` | `left`, `top`, `shouldAnimate` | `number`, `number`, `integer` | 前两个参数确定 x 轴和 y 轴偏移的值。 |
| `zoomTo(level, animate, originLeft, originTop)` | `level`, `animate`, `originLeft`, `originTop` | `number`, `boolean`, `number`, `number` | `level` 用于确定缩放到的级别。`originLeft` 和 `originTop` 是坐标应发生缩放的位置。 |
| `zoomBy(factor, animate, originLeft, originTop)` | `factor`, `animate`, `originLeft`, `originTop` | `number`, `boolean`, `number`, `number` | `factor` 用于确定缩放的因子。`originLeft` 和 `originTop` 是坐标应发生缩放的位置。 |
| `getScrollPosition()` | / | / | 返回具有两个数字作为属性的对象：`left` 和 `top`。这些数字分别表示用户从左侧和顶部滚动的距离。 |
| `anchorScroll(shouldAnimate)` | `shouldAnimate` | `boolean` | 它将滚动到与 `` `window.location.hash` `` 具有相同 id 的 `element`。如果该元素不存在，则会滚动到顶部。 |
| `freezeScroll(shouldFreeze)` | `shouldFreeze` | `boolean` | 用于禁用特定滚动的滚动。 |
| `freezeAllScrolls(shouldFreeze)` | `shouldFreeze` | `boolean` | 用于禁用应用程序中所有卷轴的滚动。 |
| `getScrollViews()` | / | `Array` | 返回滚动视图对象。 |
| `$getByHandle(handle)` | `handle` | `string` | 用于将方法连接到具有相同句柄的特定滚动视图。例如：`` `$ionicScrollDelegate.$getByHandle('my-handle').scrollTop();` `` |