# Next.js - 命令式路由

在 Next.js 中，到目前为止，我们正在使用 `Link` React 组件从一个页面导航到另一个页面。还有一种编程方式可以使用 `Router` 组件来实现相同的目的。一般来说，`Router` 组件与 `html` 标签一起使用。

更新 `pages` 目录中的 `index.js` 文件，如下所示。

```javascript
import Router from 'next/router'
import Head from 'next/head'

function HomePage(props) {
   return (
      <>
         <Head>
            <title>Welcome to Next.js!</title>
         </Head>
         <div>Welcome to Next.js!</div>
         <span onClick={() => Router.push('/posts/one')}>First Post</span>
         <br/>
         <div>Next stars: {props.stars}</div>
         <img src="/logo.png" alt="TutorialsPoint Logo" />
      </>	    
   )
}

export async function getServerSideProps(context) {
   const res = await fetch('https://api.github.com/repos/vercel/next.js')
   const json = await res.json()
   return {
      props: { stars: json.stargazers_count }
   }
}

export default HomePage
```

## 启动 Next.js 服务器

运行以下命令启动服务器 -。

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

在浏览器中打开 `localhost:3000`，您将看到以下输出。

![带路由器的主页](img/b1b4155066ee917ccdd4f64d382debcd.png)

单击第一篇文章，它不是链接，但可以单击。

![带数据的首页](img/af35400c2f3e2ca4b0c6eefac3b1f711.png)