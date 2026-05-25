# TensorFlow - 导出

* * *

在这里，我们将重点关注 TensorFlow 中的 MetaGraph 形成。这将帮助我们理解 TensorFlow 中的导出模块。MetaGraph 包含在先前训练的图上进行训练、执行评估或运行推理所需的基本信息。

以下是相同的代码片段 -

```
def export_meta_graph(filename = None, collection_list = None, as_text = False): 
   """this code writes `MetaGraphDef` to save_path/filename. 

   Arguments: 
   filename: Optional meta_graph filename including the path. collection_list: 
      List of string keys to collect. as_text: If `True`, 
      writes the meta_graph as an ASCII proto. 

   Returns: 
   A `MetaGraphDef` proto. """

```

下面提到了其典型的使用模型之一 -

```
# Build the model ... 
with tf.Session() as sess: 
   # Use the model ... 
# Export the model to /tmp/my-model.meta. 
meta_graph_def = tf.train.export_meta_graph(filename = '/tmp/my-model.meta')

```