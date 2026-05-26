# Next.js - 元数据

在 Next.js 中，我们可以借助内置的`<Head>`组件非常轻松地修改每个 React 页面的 head 部分。

[让我们更新Pages](/nextjs/nextjs_pages.htm)章节中使用的 nextjs 项目。

更新`index.js`如下：

```javascript
import Link from 'next/link'
import Head from 'next/head'

function HomePage() {
   return (
      <>
         <Head>
            <title>Welcome to Next.js!</title>
         </Head>
         <div>Welcome to Next.js!</div>
         <Link href="/posts/first"><a>First Post</a></Link>
         <br/>
         <img src="/logo.png" alt="TutorialsPoint Logo" />
      </>	    
   )
}

export default HomePage
```

更新`first.js`如下：

```javascript
import Link from 'next/link'
import Head from 'next/head'

export default function FirstPost() {
   return (
      <>
      <Head>
         <title>My First Post</title>
      </Head>
      <h1>My First Post</h1>
      <h2>
         <Link href="/">
            <a>Home</a>
         </Link>
      </h2>
      </>	  
   )
}
```

这里我们在`index.js`文件中添加了对`logo.png`的引用。

## 启动 Next.js 服务器

运行以下命令启动服务器：

```bash
npm run dev
> nextjs@1.0.0 dev \Node\nextjs
> next

ready - started server on http://localhost:3000
event - compiled successfully
event - build page: /
wait  - compiling...
event - compiled successfully
event - build page: /next/dist/pages/_error
wait  - compiling...
event - compiled successfully
```

## 验证输出

在浏览器中打开`localhost:3000`，您将看到以下输出。

![带标题的主页](img/b41d307b47a4effdc638b4bae7bba729.png)

单击“首页”链接并验证“首页”页面中的标题也已更改。

![带标题的首页](img/c8c581ec7c359e8f8fd77039b8a3ce61.png)