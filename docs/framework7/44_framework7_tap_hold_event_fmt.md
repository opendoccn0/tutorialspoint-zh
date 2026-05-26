# Framework7 - 点击保持事件

## 描述

Tap Hold 事件用于在持续并完成触摸事件后触发（启用），因此称为 Tap Hold 事件。Tap Hold 是一个内置的快速点击库。

以下参数用于禁用或启用并默认配置：

| 序列号 | 参数及说明 | 类型 | 默认 |
| :--- | :--- | :--- | :--- |
| 1 | `tapHold` 设置为 `true` 时启用点击保持事件。 | 布尔值 | `false` |
| 2 | `tapHoldDelay` 它指定在目标元素上触发 `taphold` 事件之前按住点击的持续时间。 | 数字 | `750` |
| 3 | `tapHoldPreventClicks` 单击事件后不会触发点击保持事件。 | 布尔值 | `true` |

以下代码用于启用点击保持事件：

```javascript
var myApp = new Framework7 ({
   tapHold: true //enable tap hold events
});

var $$ = Dom7;

$$('.some-link').on('taphold', function () {
   myApp.alert('Tap hold fired!');
});
```