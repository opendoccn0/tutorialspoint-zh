# Flex - 视觉效果

***

我们可以使用效果的概念向 Flex 应用程序添加 Behave。例如，当一个文本框获得焦点时，我们可以使其文本变得更粗，并使其尺寸稍大一些。

每个效果都继承自 `Effect` 类的属性，而 `Effect` 类又继承自 `EventDispatcher` 和其他顶级类的属性。

| 先生编号 | 效果及说明 |
| --- | --- |
| 1 | [弹性效果类](/flex/flex_effect_class.htm) `Effect` 类是一个抽象基类，定义了所有 Flex 效果的基本功能。此类定义所有效果的基础工厂类。 |

## 基本效果

以下是一些重要的基本视觉效果 -

| 先生编号 | 效果及说明 |
| --- | --- |
| 1 | [褪色](/flex/flex_fade_effect.htm) 淡入淡出效果可对组件的 alpha 属性进行动画处理。 |
| 2 | [向左擦拭](/flex/flex_wipeleft_effect.htm) `WipeLeft` 类定义向左擦除效果。 |
| 3 | [右擦除](/flex/flex_wiperight_effect.htm) `WipeRight` 类定义右擦除效果。 |
| 4 | [移动3D](/flex/flex_move3d_effect.htm) `Move3D` 类在 x、y 和 z 维度上移动目标对象。 |
| 5 | [缩放3D](/flex/flex_scale3d_effect.htm) `Scale3D` 类围绕变换中心在三个维度上缩放目标对象。 |
| 6 | [旋转3D](/flex/flex_rotate3d_effect.htm) `Rotate3D` 类围绕 x、y 或 z 轴在三个维度上旋转目标对象。 |
| 7 | [动画](/flex/flex_animate_effect.htm) 此动画效果可以对值之间的任意属性集进行动画处理。通过设置 `MotionPaths` 属性来指定要设置动画的属性和值。 |