# NumPy - 数组操作

## 改变形状

| 序号 | 形状及描述 |
| :--- | :--- |
| 1 | [`reshape()`](/numpy/numpy_reshape.htm) 为数组提供新的形状而不更改其数据 |
| 2 | [`flat`](/numpy/numpy_ndarray_flat.htm) 数组上的一维迭代器 |
| 3 | [`flatten()`](/numpy/numpy_ndarray_flatten.htm) 返回折叠成一维的数组的副本 |
| 4 | [`ravel()`](/numpy/numpy_ndarray_ravel.htm) 返回连续的展平数组 |

## 转置操作

| 序号 | 操作及说明 |
| :--- | :--- |
| 1 | [`transpose()`](/numpy/numpy_transpose.htm) 排列数组的维度 |
| 2 | [`ndarray.T`](/numpy/numpy_ndarray_t.htm) 与 `self.transpose()` 相同 |
| 3 | [`rollaxis()`](/numpy/numpy_rollaxis.htm) 向后滚动指定轴 |
| 4 | [`swapaxes()`](/numpy/numpy_swapaxes.htm) 交换数组的两个轴 |

## 改变尺寸

| 序号 | 尺寸及描述 |
| :--- | :--- |
| 1 | [`broadcast`](/numpy/numpy_broadcast.htm) 生成一个模仿广播的对象 |
| 2 | [`broadcast_to()`](/numpy/numpy_broadcast_to.htm) 将数组广播为新形状 |
| 3 | [`expand_dims()`](/numpy/numpy_expand_dims.htm) 扩展数组的形状 |
| 4 | [`squeeze()`](/numpy/numpy_squeeze.htm) 从数组形状中删除单维条目 |

## 连接数组

| 序号 | 数组和描述 |
| :--- | :--- |
| 1 | [`concatenate()`](/numpy/numpy_concatenate.htm) 沿现有轴连接数组序列 |
| 2 | [`stack()`](/numpy/numpy_stack.htm) 沿新轴连接数组序列 |
| 3 | [`hstack()`](/numpy/numpy_hstack.htm) 水平顺序堆叠数组（按列） |
| 4 | [`vstack()`](/numpy/numpy_vstack.htm) 按顺序垂直（按行）堆叠数组 |

## 分割数组

| 序号 | 数组和描述 |
| :--- | :--- |
| 1 | [`split()`](/numpy/numpy_split.htm) 将数组拆分为多个子数组 |
| 2 | [`hsplit()`](/numpy/numpy_hsplit.htm) 将数组水平拆分为多个子数组（按列） |
| 3 | [`vsplit()`](/numpy/numpy_vsplit.htm) 将数组垂直（按行）拆分为多个子数组 |

## 添加/删除元素

| 序号 | 元素和描述 |
| :--- | :--- |
| 1 | [`resize()`](/numpy/numpy_resize.htm) 返回具有指定形状的新数组 |
| 2 | [`append()`](/numpy/numpy_append.htm) 将值附加到数组末尾 |
| 3 | [`insert()`](/numpy/numpy_insert.htm) 沿给定轴在给定索引之前插入值 |
| 4 | [`delete()`](/numpy/numpy_delete.htm) 返回一个新数组，其中沿轴的子数组被删除 |
| 5 | [`unique()`](/numpy/numpy_unique.htm) 查找数组的唯一元素 |