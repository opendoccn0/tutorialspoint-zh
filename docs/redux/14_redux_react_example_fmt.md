# Redux - React 示例

这是一个 React 和 Redux 应用程序的小例子。您还可以尝试开发小型应用程序。下面给出了增加或减少计数器的示例代码 -

这是根文件，负责创建 store 并渲染我们的 React 应用程序组件。

```javascript
/src/index.js

import React from 'react'
import { render } from 'react-dom'
import { Provider } from 'react-redux'
import { createStore } from 'redux';
import reducer from '../src/reducer/index'
import App from '../src/App'
import './index.css';

const store = createStore(
   reducer,
   window.__REDUX_DEVTOOLS_EXTENSION__ && 
   window.__REDUX_DEVTOOLS_EXTENSION__()
)
render(
   <Provider store = {store}>
      <App />
   </Provider>, document.getElementById('root')
)
```

## React 根组件

这是我们的 React 根组件。它负责将计数器容器组件渲染为子组件。

```javascript
/src/app.js

import React, { Component } from 'react';
import './App.css';
import Counter from '../src/container/appContainer';

class App extends Component {
   render() {
      return (
         <div className = "App">
            <header className = "App-header">
               <Counter/>
            </header>
         </div>
      );
   }
}
export default App;
```

## 容器组件

以下是容器组件，负责向 React 组件提供 Redux 的状态 -

```javascript
/container/counterContainer.js

import { connect } from 'react-redux'
import Counter from '../component/counter'
import { increment, decrement, reset } from '../actions';

const mapStateToProps = (state) => {
   return {
      counter: state
   };
};
const mapDispatchToProps = (dispatch) => {
   return {
      increment: () => dispatch(increment()),
      decrement: () => dispatch(decrement()),
      reset: () => dispatch(reset())
   };
};
export default connect(mapStateToProps, mapDispatchToProps)(Counter);
```

## 视图组件

下面给出的是负责视图部分的反应组件 -

```javascript
/component/counter.js
import React, { Component } from 'react';
class Counter extends Component {
   render() {
      const {counter,increment,decrement,reset} = this.props;
      return (
         <div className = "App">
            <div>{counter}</div>
            <div>
               <button onClick = {increment}>INCREMENT BY 1</button>
            </div>
            <div>
               <button onClick = {decrement}>DECREMENT BY 1</button>
            </div>
            <button onClick = {reset}>RESET</button>
         </div>
      );
   }
}
export default Counter;
```

## 动作创建者

以下是负责创建动作的动作创建者 -

```javascript
/actions/index.js
export function increment() {
   return {
      type: 'INCREMENT'
   }
}
export function decrement() {
   return {
      type: 'DECREMENT'
   }
}
export function reset() {
   return { type: 'RESET' }
}
```

## Reducer 文件

下面，我们展示了负责更新 Redux 中状态的 reducer 文件的代码行。

```javascript
reducer/index.js
const reducer = (state = 0, action) => {
   switch (action.type) {
      case 'INCREMENT': return state + 1
      case 'DECREMENT': return state - 1
      case 'RESET' : return 0
      default: return state
   }
}
export default reducer;
```

## 应用程序状态展示

最初，该应用程序如下所示 -

![应用程序外观](img/fb398fcb0fc5ab3e02a38a1b50108cf4.png)

当我单击增量两次时，输出屏幕将如下所示 -

![输出屏幕](img/c62b33156f8d38f47f8c513d00e459e9.png)

当我们递减一次时，它会显示以下屏幕 -

![递减](img/c0de74dce76fe870cb35a02713151558.png)

重置将使应用程序返回到初始状态，即计数器值 0。如下所示 -

![初始状态](img/f386ab3b0485023823bad06ec00bbd97.png)

## Redux 开发工具

让我们了解当第一个增量操作发生时 Redux 开发工具会发生什么 -

![Redux 开发工具](img/0a67930503fd9754505466bef7fb816b.png)

应用程序的状态将移动到仅调度增量操作并跳过其余操作的时间。

我们鼓励自己开发一个小型的 Todo App 作为作业，并更好地理解 Redux 工具。