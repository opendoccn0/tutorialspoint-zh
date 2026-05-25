# React Native - 道具

* * *

在上一章中，我们向您展示了如何使用可变**状态**。在本章中，我们将向您展示如何将 state 和**props**结合起来。

展示组件应该通过传递**props**来获取所有数据。只有容器组件才应该有**状态**。

## 容器组件

我们现在将了解什么是容器组件以及它是如何工作的。

### 理论

现在我们将更新我们的容器组件。该组件将处理状态并将道具传递给演示组件。

容器组件仅用于处理状态。所有与视图相关的功能（样式等）都将在演示组件中处理。

### 例子

如果我们想使用上一章中的示例，我们需要从渲染函数中删除**Text**元素，因为该元素用于向用户呈现文本。这应该位于演示组件内。

让我们回顾一下下面给出的示例中的代码。我们将导入**PresentationalComponent**并将其传递给渲染函数。

当我们导入**PresentationalComponent**并将其传递给渲染函数后，我们需要传递props。**我们将通过将myText = {this.state.myText}**和**deleteText = {this.deleteText}**添加到**<PresentationalComponent>**来传递道具。现在，我们将能够在演示组件内访问它。

**应用程序.js**

```
import React from 'react';
import { StyleSheet, Text, View } from 'react-native';
import PresentationalComponent from './PresentationalComponent'

export default class App extends React.Component {
   state = {
      myState: 'Lorem ipsum dolor sit amet, consectetur adipisicing elit, used do eiusmod
      tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis
      nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis
      aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat
      nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui
      officia deserunt mollit anim id est laborum.'
   }
   updateState = () => {
      this.setState({ myState: 'The state is updated' })
   }
   render() {
      return (
         <View>
            <PresentationalComponent myState = {this.state.myState} updateState = {this.updateState}/>
         </View>
      );
   }
}

```

## 展示组件

我们现在将了解什么是演示组件以及它是如何工作的。

### 理论

展示组件应该仅用于向用户展示视图。这些组件没有状态。他们接收所有数据和函数作为道具。

最佳实践是使用尽可能多的演示组件。

### 例子

正如我们在上一章中提到的，我们将 EC6 函数语法用于表示组件。

**我们的组件将接收 props，返回视图元素，使用{props.myText}**呈现文本，并在用户单击文本时调用**{props.deleteText}函数。**

**展示组件.js**

```
import React, { Component } from 'react'
import { Text, View } from 'react-native'

const PresentationalComponent = (props) => {
   return (
      <View>
         <Text onPress = {props.updateState}>
            {props.myState}
         </Text>
      </View>
   )
}
export default PresentationalComponent

```

**现在，我们拥有与State**章节中相同的功能。唯一的区别是我们将代码重构为容器和表示组件。

您可以运行该应用程序并查看文本，如以下屏幕截图所示。

![React Native 属性](img/6285de1c1837f7e92167bcb6044ba7d8.png)

如果您单击文本，它将从屏幕上删除。

![React Native Props 已更新](img/2b3c27a642326a46a094505acd44e299.png)