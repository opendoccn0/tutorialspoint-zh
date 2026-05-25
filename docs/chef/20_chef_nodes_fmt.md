# 厨师 - 节点

* * *

`Knife 预检`会在将某个说明书上传到 Chef 服务器之前显示有关使用某个说明书的所有节点的详细信息。

## 入门

为了开始，我们需要安装 `knife-preflight` gem。

**步骤 1** - 定义 `Gemfile` 中的路径。

```ruby
vipin@laptop:~/chef-repo $ subl Gemfile 
source 'https://rubygems.org' 
gem 'knife-preflight'
```

**步骤2** - 运行 `bundler` 来安装 `knife-preflight` gem。

```bash
vipin@laptop:~/chef-repo $ bundle install 
Fetching gem metadata from https://rubygems.org/ 
...TRUNCATED OUTPUT... 
Installing knife-preflight (0.1.6)
```

## 工作方式

在给定的食谱上运行 `knife preflight`。

我们可以运行 `preflight` 命令来找出哪些节点和角色在其扩展运行列表中具有给定的说明书。

```bash
vipin@laptop:~/chef-repo $ knife preflight ntp 
Searching for nodes containing ntp OR ntp::default in their 
expanded run_list... 
2 Nodes found 
www-staging.example.com 
cms-staging.example.com 
Searching for roles containing ntp OR ntp::default in their 
expanded run_list... 
3 Roles found 
your_cms_role 
your_www_role 
your_app_role 
Found 6 nodes and 3 roles using the specified search 
criteria
```

在节点上执行说明书有多种方法。

*   您可以通过将食谱添加到节点的运行列表来将其直接分配给节点。
*   您可以将食谱添加到角色并将角色添加到节点的运行列表。
*   您可以将角色添加到另一个角色的运行列表中，并将该另一个角色添加到节点的运行列表中。
*   一本食谱可以是另一本使用过的食谱的依赖项。

无论菜谱最终如何出现在节点的运行列表中，`knife preflight` 命令都会捕获它，因为 Chef 将所有扩展的角色和菜谱列表存储在节点属性中。`knife preflight` 命令会发出对这些节点属性的搜索。