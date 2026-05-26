# React Native - HTTP

在本章中，我们将向您展示如何使用`fetch`来处理网络请求。

### `应用程序.js`

```javascript
import React from 'react';
import HttpExample from './http_example.js'

const App = () => {
   return (
      <HttpExample />
   )
}
export default App
```

## 使用获取

一旦组件安装完毕，我们将使用`componentDidMount`生命周期方法从服务器加载数据。该函数将向服务器发送 GET 请求，返回 JSON 数据，将输出记录到控制台并更新我们的状态。

### `http_example.js`

```javascript
import React, { Component } from 'react'
import { View, Text } from 'react-native'

class HttpExample extends Component {
   state = {
      data: ''
   }
   componentDidMount = () => {
      fetch('https://jsonplaceholder.typicode.com/posts/1', {
         method: 'GET'
      })
      .then((response) => response.json())
      .then((responseJson) => {
         console.log(responseJson);
         this.setState({
            data: responseJson
         })
      })
      .catch((error) => {
         console.error(error);
      });
   }
   render() {
      return (
         <View>
            <Text>
               {this.state.data.body}
            </Text>
         </View>
      )
   }
}
export default HttpExample
```

### 输出

![React Native HTTP](img/3339489cc3352104d7774e58b4bece4d.png)