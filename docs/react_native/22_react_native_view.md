# React Native - 查看

* * *

View 是 React Native 中最常见的元素。您可以将其视为Web 开发中使用的**div**元素的等效项。

## 用例

现在让我们看看一些常见的用例。

*   当您需要将元素包装在容器内时，可以使用**View**作为容器元素。

*   当你想在父元素中嵌套更多元素时，父元素和子元素都可以是**View**。它可以有任意数量的孩子。

*   当你想要设置不同元素的样式时，你可以将它们放置在**View**中，因为它支持**style**属性、**flexbox**等。

*   **View**还支持合成触摸事件，这可用于不同的目的。

我们已经在前面的章节中使用了**View**，并且我们也将在几乎所有后续章节中使用它。View可以被假定为 React **Native**中的默认元素。在下面给出的示例中，我们将嵌套两个视图和一个文本。

### 应用程序.js

```
import React, { Component } from 'react'
import { View, Text } from 'react-native'

const App = () => {
   return (
      <View>
         <View>
            <Text>This is my text</Text>
         </View>
      </View>
   )
}
export default App

```

### 输出

![道具更新](img/9adc6ddbc6c8ec4ee6d65d73ab4fa1a3.png)