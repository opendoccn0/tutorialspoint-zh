# ReactJS - CLI 命令

让我们在本章中学习 `Create React App` 命令行应用程序中可用的基本命令。

## 创建一个新应用程序

`Create React App` 提供了多种创建 React 应用程序的方法。

使用 `npx` 脚本。

```
npx create-react-app <react-app-name>
npx create-react-app hello-react-app
```

使用 `npm` 包管理器。

```
npm init react-app <react-app-name>
npm init react-app hello-react-app
```

使用 `yarn` 包管理器。

```
yarn init react-app <react-app-name>
yarn init react-app hello-react-app
```

## 选择模板

`Create React App` 使用默认模板创建 React 应用程序。模板是指具有某些内置功能的初始代码。npm 包服务器中有数百个具有许多高级功能的模板。`Create React App` 允许用户通过 `--template` 命令行开关选择模板。

```
create-react-app my-app --template typescript
```

上面的命令将使用 npm 服务器中的 `cra-template-typescript` 包创建 React 应用程序。

## 安装依赖项

React 依赖包可以使用普通的 `npm` 或 `yarn` 包命令安装，因为 React 使用 `npm` 和 `yarn` 推荐的项目结构。

使用 `npm` 包管理器。

```
npm install --save react-router-dom
```

使用 `yarn` 包管理器。

```
yarn add react-router-dom
```

## 运行应用程序

React 应用程序可以使用 `npm` 或 `yarn` 命令启动，具体取决于项目中使用的包管理器。

使用 `npm` 包管理器。

```
npm start
```

使用 `yarn` 包管理器。

```
yarn start
```

要以安全模式 (HTTPS) 运行应用程序，请在启动应用程序之前设置环境变量 `HTTPS` 并将其设置为 `true`。例如，在 Windows 命令提示符 (`cmd.exe`) 中，以下命令设置 `HTTPS` 并启动应用程序为 HTTPS 模式。

```
set HTTPS=true && npm start
```