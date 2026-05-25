# Chef - 环境变量

* * *

环境变量是使 Chef Recipe 在任何特定节点上成功运行的关键方法。有多种方法可以实现此目的，可以手动设置，也可以使用 Shell 脚本。我们需要在这里通过配方设置它们。

为此，我们需要有一个说明书，我们将使用 test_cookbook 和一个包含 test_cookbook 的运行列表。

## 使用 Chef Recipe 设置环境变量

**步骤 1** - 使用环境变量更新食谱的默认食谱。

```
vipin@laptop:~/chef-repo $ subl cookbooks/test_cookbook/recipes/default.rb  
ENV['MESSAGE'] = 'Testing environment variable update with chef !'  
execute 'print value of environment variable $MESSAGE' do 
   command 'echo $MESSAGE > /tmp/message' 
end

```

**步骤 2** - 将更新后的食谱上传到服务器。

```
vipin@laptop:~/chef-repo $ knife cookbook upload test_cookbook 
Uploading my_cookbook [0.1.0] 

```

**步骤 3** - 运行 Chef 客户端来创建临时文件。

```
user@server:~$ sudo chef-client 
...TRUNCATED OUTPUT... 
[2013-01-25T15:01:57+00:00] INFO: Processing execute[print 
value of environment variable $MESSAGE] action run 
(my_cookbook::default line 11) 
[2013-01-25T15:01:57+00:00] INFO: execute[print value of 
environment variable $MESSAGE] ran successfully 
...TRUNCATED OUTPUT... 

```

## 验证变量

```
user@server:~$ cat /tmp/message 
Hello from Chef

```

## 工作方式

Ruby 通过 ENV 公开当前环境变量**——一个**哈希值来读取和修改环境变量。

## 执行资源

我们可以使用执行资源在 Cookbook 的 Chef 默认菜谱中执行相同的操作。

```
mma@laptop:~/chef-repo $ subl cookbooks/test_cookbook/recipes/default.rb  
execute 'print value of environment variable $MESSAGE' do 
   command 'echo $MESSAGE > /tmp/message' 
   environment 'MESSAGE' => 'Hello from the execute resource' 
end 

```

**注意**- 使用 ENV 设置环境变量将使该变量在整个 Chef 运行期间可用。相反，将其传递给执行资源只会使其可用于该资源执行的一个命令。