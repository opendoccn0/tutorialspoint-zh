# 设计与分析 Max Cliques

在无向图中，团是给定图的完整子图。完全子图是指该子图的所有顶点都与该子图的所有其他顶点相连。

最大团问题是寻找图的最大团的计算问题。`Max clique` 用于许多现实世界的问题。

让我们考虑一个社交网络应用程序，其中顶点代表人们的个人资料，边代表图中的相互熟人。在此图中，派系代表彼此认识的人的子集。

为了找到最大团，可以系统地检查所有子集，但这种强力搜索对于包含几十个顶点的网络来说太耗时。

## 最大派系算法

寻找图的最大团的算法相对简单。该过程的步骤如下：

步骤 1：将具有非空顶点和边集的图作为算法的输入。

步骤 2：创建一个输出集，如果边形成图的团，则将边添加到其中。

步骤 3：迭代重复步骤 2，直到图的所有顶点都被检查完毕，并且列表不再进一步形成派系。

步骤 4：然后回溯输出集以检查哪个派具有最大边缘。

### 伪代码

```
Algorithm: Max-Clique (G, n, k)
S := ф
for i = 1 to k do
   t := choice (1…n) 
   if t є S then
      return failure
   S := S U t 
for all pairs (i, j) such that i є S and j є S and i ≠ j do
   if (i, j) is not a edge of the graph then 
      return failure
return success
```

### 分析

`Max-Clique` 问题是一种非确定性算法。在此算法中，首先我们尝试确定一组 `k` 个不同的顶点，然后尝试测试这些顶点是否形成完整的图。

没有多项式时间确定性算法可以解决这个问题。该问题是 `NP` 完全问题。

**例子**

看一下下图。这里，包含顶点 2、3、4 和 6 的子图形成完整图。因此，这个子图是一个 `派系`。由于这是所提供图的最大完整子图，因此它是一个 `4-Clique`。

![马克斯派系](img/5fb83ba0aab280c0e76c84994eecb6f3.png)

### 例子

[C](javascript:void(0);) [C++](javascript:void(0);) [Java](javascript:void(0);) [Python](javascript:void(0);)

```c
#include <stdio.h>
#define MAX 100
int store[MAX], n;
int graph[MAX][MAX];
int d[MAX];
int max(int a, int b){
    if(a > b){
        return a;
    }
    else{
        return b;
    }
}
int is_clique(int b)
{
   for (int i = 1; i < b; i++) {
      for (int j = i + 1; j < b; j++) {
         if (graph[store[i]][store[j]] == 0) {
            return 0;
         }
      }
   }
    return 1;
}
int maxCliques(int i, int l)
{
    int max_ = 0;
    for (int j = i + 1; j <= n; j++) {
        store[l] = j;
        if (is_clique(l + 1)) {
            max_ = max(max_, l);
            max_ = max(max_, maxCliques(j, l + 1));
        }
    }
    return max_;
}
int main()
{
    int edges[][2] = { { 1, 4 }, { 4, 6 }, { 1, 6 },
                       { 3, 3 }, { 4, 2 }, { 8, 12 } };
    int size = sizeof(edges) / sizeof(edges[0]);
    n = 6;
    for (int i = 0; i < size; i++) {
        graph[edges[i][0]][edges[i][1]] = 1;
        graph[edges[i][1]][edges[i][0]] = 1;
        d[edges[i][0]]++;
        d[edges[i][1]]++;
    }
    printf("Max clique: %d\n", maxCliques(0, 1));
    return 0;
}
```

### 输出

```
Max clique: 3
```

```cpp
using namespace std;
#include<iostream>
const int MAX = 100;
// Storing the vertices
int store[MAX], n;
// Graph
int graph[MAX][MAX];
// Degree of the vertices
int d[MAX];
// Function to check if the given set of vertices in store array is a clique or not
bool is_clique(int b)
{
	// Run a loop for all set of edges
	for (int i = 1; i < b; i++) {
		for (int j = i + 1; j < b; j++)

			// If any edge is missing
			if (graph[store[i]][store[j]] == 0)
				return false;
	}
	return true;
}
// Function to find all the sizes of maximal cliques
int maxCliques(int i, int l)
{
	// Maximal clique size
	int max_ = 0;
	// Check if any vertices from i+1 can be inserted
	for (int j = i + 1; j <= n; j++) {
		// Add the vertex to store
		store[l] = j;
		// If the graph is not a clique of size k then
		// it cannot be a clique by adding another edge
		if (is_clique(l + 1)) {
			// Update max
			max_ = max(max_, l);
			// Check if another edge can be added
			max_ = max(max_, maxCliques(j, l + 1));
		}
	}
	return max_;
}
// Driver code
int main()
{
	int edges[][2] = { { 1, 4 }, { 4, 6 }, { 1, 6 },
					{ 3, 3 }, { 4, 2 }, { 8, 12 } };
	int size = sizeof(edges) / sizeof(edges[0]);
	n = 6;
	for (int i = 0; i < size; i++) {
		graph[edges[i][0]][edges[i][1]] = 1;
		graph[edges[i][1]][edges[i][0]] = 1;
		d[edges[i][0]]++;
		d[edges[i][1]]++;
	}
	cout <<"Max clique: "<<maxCliques(0, 1);
	return 0;
}
```

### 输出

```
Max clique: 3
```

```java
import java.util.ArrayList;
import java.util.List;
public class MaxCliques {
    static final int MAX = 100;
    static int[] store = new int[MAX];
    static int[][] graph = new int[MAX][MAX];
    static int[] d = new int[MAX];
    static int n;
    // Function to check if the given set of vertices in store array is a clique or not
    static boolean isClique(int b) {
        for (int i = 1; i < b; i++) {
            for (int j = i + 1; j < b; j++)
                if (graph[store[i]][store[j]] == 0)
                    return false;
        }
        return true;
    }
    // Function to find all the sizes of maximal cliques
    static int maxCliques(int i, int l) {
        int max_ = 0;
        for (int j = i + 1; j <= n; j++) {
            store[l] = j;
            if (isClique(l + 1)) {
                max_ = Math.max(max_, l);
                max_ = Math.max(max_, maxCliques(j, l + 1));
            }
        }
        return max_;
    }
    // Driver code
    public static void main(String[] args) {
        int[][] edges = { { 1, 4 }, { 4, 6 }, { 1, 6 },
                { 3, 3 }, { 4, 2 }, { 8, 12 } };
        int size = edges.length;
        n = 6;
        for (int i = 0; i < size; i++) {
            graph[edges[i][0]][edges[i][1]] = 1;
            graph[edges[i][1]][edges[i][0]] = 1;
            d[edges[i][0]]++;
            d[edges[i][1]]++;
        }
        System.out.println("Max cliques: " + maxCliques(0, 1));
    }
}
```

### 输出

```
Max cliques: 3
```

```python
MAX = 100
# Storing the vertices
store = [0] * MAX
n = 0
# Graph
graph = [[0] * MAX for _ in range(MAX)]
# Degree of the vertices
d = [0] * MAX
# Function to check if the given set of vertices in store array is a clique or not
def is_clique(b):
    # Run a loop for all set of edges
    for i in range(1, b):
        for j in range(i + 1, b):
            # If any edge is missing
            if graph[store[i]][store[j]] == 0:
                return False
    return True
# Function to find all the sizes of maximal cliques
def maxCliques(i, l):
    # Maximal clique size
    max_ = 0
    # Check if any vertices from i+1 can be inserted
    for j in range(i + 1, n + 1):
        # Add the vertex to store
        store[l] = j
        # If the graph is not a clique of size k then
        # it cannot be a clique by adding another edge
        if is_clique(l + 1):
            # Update max
            max_ = max(max_, l)
            # Check if another edge can be added
            max_ = max(max_, maxCliques(j, l + 1))
    return max_
# Driver code
def main():
    global n
    edges = [(1, 4), (4, 6), (1, 6),
             (3, 3), (4, 2), (8, 12)]
    size = len(edges)
    n = 6
    for i in range(size):
        graph[edges[i][0]][edges[i][1]] = 1
        graph[edges[i][1]][edges[i][0]] = 1
        d[edges[i][0]] += 1
        d[edges[i][1]] += 1
    print("Max cliques:" ,maxCliques(0, 1))
if __name__ == "__main__":
    main()
```

### 输出

```
Max cliques: 3
```