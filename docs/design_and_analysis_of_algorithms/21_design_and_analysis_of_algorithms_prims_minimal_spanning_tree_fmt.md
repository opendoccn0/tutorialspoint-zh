# Prim 的最小生成树

[*上一页*](/data_structures_algorithms/)*[下一页](/data_structures_algorithms/)* **Prim 的最小生成树算法是查找图的最小生成树的有效方法之一。最小生成树是一个子图，它将主图中存在的所有顶点与最少可能的边和最小成本（分配给每个边的权重之和）连接起来。

该算法与任何最短路径算法类似，从设置为根的顶点开始，通过确定成本最低的相邻边遍历图中的所有顶点。

![图的生成树](img/e7bf74af7a28948bcd4a3ec33e8eebcf.png)

## 普里姆算法

为了执行 `prim` 算法，算法采用的输入是图 `G {V, E}`，其中 `V` 是顶点集，`E` 是边集，以及源顶点 `S`。图 `G` 的最小生成树作为输出获得。

### 算法

*   声明一个数组 `Visited[]` 来存储访问过的顶点，首先将任意根（例如 `S`）添加到访问过的数组中。
*   检查最后访问的顶点的相邻顶点是否存在于 `visited[]` 数组中。
*   如果顶点不在 `visited[]` 数组中，则比较边的成本，并将成本最小的边添加到输出生成树中。
*   具有最小成本边的相邻未访问顶点被添加到 `visited[]` 数组中，并且最小成本边被添加到最小生成树输出中。
*   对图中所有未访问的顶点重复步骤 2 和 4，以获得给定图的完整最小生成树输出。
*   计算获得的最小生成树的成本。

### 例子

*   对于下面给出的以 `S` 作为任意根的图，使用 `prim` 方法（贪婪方法）查找最小生成树。

![最小生成树](img/c53f1b246780cb902f4e52a8fbe62d33.png)

### 解决方案

**步骤1**

创建一个访问数组来存储所有访问过的顶点。

```
V = { }
```

任意根被称为 `S`，因此在连接到 `S` 的所有边中，我们需要找到成本最小的边。

```
S → B = 8
V = {S, B}
```

![点到点](img/8f4f8ffc08dc44c8d2a6f9cc1043071b.png)

**第2步**

由于 `B` 是最后访问的，因此检查连接到顶点 `B` 的成本最低的边。

```
B → A = 9
B → C = 16
B → E = 14
```

因此，`B → A` 是添加到生成树的边。

```
V = {S, B, A}
```

![乙到甲](img/02a2bc2a7ef8dc009f8f98fbc472e544.png)

**步骤3**

由于 `A` 是最后访问的，因此检查连接到顶点 `A` 的成本最低的边。

```
A → C = 22
A → B = 9
A → E = 11
```

但 `A → B` 已经在生成树中，检查下一个成本最低的边。因此，`A→E`被添加到生成树中。

```
V = {S, B, A, E}
```

![从a到e](img/6e92733ce037cc6acf6ab8e1ce303460.png)

**步骤4**

由于 `E` 是最后访问的，因此检查连接到顶点 `E` 的成本最低的边。

```
E → C = 18
E → D = 3
```

因此，`E→D`被添加到生成树中。

```
V = {S, B, A, E, D}
```

![从e到d](img/52736f49bac7042758689ddbc786b678.png)

**步骤5**

由于 `D` 是最后访问的，因此检查连接到顶点 `D` 的最低成本边。

```
D → C = 15
E → D = 3
```

因此，`D→C`被添加到生成树中。

```
V = {S, B, A, E, D, C}
```

![d 到 c](img/0dc2ebea294744d04f84457819d58733.png)

以最小成本=46得到最小生成树。

### 例子

最终程序实现了 `Prim` 的最小生成树问题，该问题将成本邻接矩阵作为输入，并打印生成树作为输出以及最小成本。

[C](javascript:void(0);) [C++](javascript:void(0);) [Java](javascript:void(0);) [Python](javascript:void(0);)

```c
#include<stdio.h>
#include<stdlib.h>
#define inf 99999
#define MAX 10
int G[MAX][MAX] = {
   {0, 19, 8},
   {21, 0, 13},
   {15, 18, 0}
};
int S[MAX][MAX], n;
int prims();
int main(){
   int i, j, cost;
   n = 3;
   cost=prims();
   printf("\nSpanning tree:");
   for(i=0; i<n; i++) {
      printf("\n");
      for(j=0; j<n; j++)
         printf("%d\t",S[i][j]);
   }
   printf("\nMinimum cost = %d", cost);
   return 0;
}
int prims(){
   int C[MAX][MAX];
   int u, v, min_dist, dist[MAX], from[MAX];
   int visited[MAX],ne,i,min_cost,j;

   //create cost[][] matrix,spanning[][]
   for(i=0; i<n; i++)
      for(j=0; j<n; j++) {
         if(G[i][j]==0)
            C[i][j]=inf;
         else
            C[i][j]=G[i][j];
         S[i][j]=0;
      }

   //initialise visited[],distance[] and from[]
   dist[0]=0;
   visited[0]=1;
   for(i=1; i<n; i++) {
      dist[i] = C[0][i];
      from[i] = 0;
      visited[i] = 0;
   }
   min_cost = 0; //cost of spanning tree
   ne = n-1; //no. of edges to be added
   while(ne > 0) {

      //find the vertex at minimum distance from the tree
      min_dist = inf;
      for(i=1; i<n; i++)
         if(visited[i] == 0 && dist[i] < min_dist) {
            v = i;
            min_dist = dist[i];
         }
      u = from[v];

      //insert the edge in spanning tree
      S[u][v] = dist[v];
      S[v][u] = dist[v];
      ne--;
      visited[v]=1;

      //updated the distance[] array
      for(i=1; i<n; i++)
         if(visited[i] == 0 && C[i][v] < dist[i]) {
            dist[i] = C[i][v];
            from[i] = v;
         }
      min_cost = min_cost + C[u][v];
   }
   return(min_cost);
}
```

### 输出

```
Spanning tree:
0	0	8	
0	0	13	
8	13	0	
Minimum cost = 26
```

```cpp
#include<iostream>
#define inf 999999
#define MAX 10
using namespace std;
int G[MAX][MAX] = {
   {0, 19, 8},
   {21, 0, 13},
   {15, 18, 0}
};
int S[MAX][MAX], n;
int prims();
int main(){
   int i, j, cost;
   n = 3;
   cost=prims();
   cout <<"Spanning tree:";
   for(i=0; i<n; i++) {
      cout << endl;
      for(j=0; j<n; j++)
         cout << S[i][j] << " ";
   }
   cout << "\nMinimum cost = " << cost;
   return 0;
}
int prims(){
   int C[MAX][MAX];
   int u, v, min_dist, dist[MAX], from[MAX];
   int visited[MAX],ne,i,min_cost,j;

   //create cost matrix and spanning tree
   for(i=0; i<n; i++)
      for(j=0; j<n; j++) {
         if(G[i][j]==0)
            C[i][j]=inf;
         else
            C[i][j]=G[i][j];
         S[i][j]=0;
      }

   //initialise visited[],distance[] and from[]
   dist[0]=0;
   visited[0]=1;
   for(i=1; i<n; i++) {
      dist[i] = C[0][i];
      from[i] = 0;
      visited[i] = 0;
   }
   min_cost = 0; //cost of spanning tree
   ne = n-1; //no. of edges to be added
   while(ne > 0) {

      //find the vertex at minimum distance from the tree
      min_dist = inf;
      for(i=1; i<n; i++)
         if(visited[i] == 0 && dist[i] < min_dist) {
            v = i;
            min_dist = dist[i];
         }
      u = from[v];

      //insert the edge in spanning tree
      S[u][v] = dist[v];
      S[v][u] = dist[v];
      ne--;
      visited[v]=1;

      //updated the distance[] array
      for(i=1; i<n; i++)
         if(visited[i] == 0 && C[i][v] < dist[i]) {
            dist[i] = C[i][v];
            from[i] = v;
         }
      min_cost = min_cost + C[u][v];
   }
   return(min_cost);
}
```

### 输出

```
Spanning tree:
0 0 8 
0 0 13 
8 13 0 
Minimum cost = 26
```

```java
public class prims {
   static int inf = 999999;
   static int MAX = 10;
   static int G[][] = {
       {0, 19, 8},
       {21, 0, 13},
       {15, 18, 0}
   };
   static int S[][] = new int[MAX][MAX];
   static int n;
   public static void main(String args[]) {
      int i, j, cost;
      n = 3;
      cost=prims();
      System.out.println("Spanning tree: ");
      for(i=0; i<n; i++) {
         System.out.println();
         for(j=0; j<n; j++)
            System.out.print(S[i][j] + " ");
      }
      System.out.println("\nMinimum cost = " + cost);
   }
   static int prims() {
      int C[][] = new int[MAX][MAX];
      int u, v = 0, min_dist;
      int dist[] = new int[MAX];
      int from[] = new int[MAX];
      int visited[] = new int[MAX];
      int ne,i,min_cost,j;
      //create cost matrix and spanning tree
      for(i=0; i<n; i++)
         for(j=0; j<n; j++) {
            if(G[i][j]==0)
               C[i][j]=inf;
            else
               C[i][j]=G[i][j];
            S[i][j]=0;
         }
      //initialise visited[],distance[] and from[]
      dist[0]=0;
      visited[0]=1;
      for(i=1; i<n; i++) {
         dist[i] = C[0][i];
         from[i] = 0;
         visited[i] = 0;
      }
      min_cost = 0; //cost of spanning tree
      ne = n-1; //no. of edges to be added
      while(ne > 0) {
         //find the vertex at minimum distance from the tree
         min_dist = inf;
         for(i=1; i<n; i++)
            if(visited[i] == 0 && dist[i] < min_dist) {
               v = i;
               min_dist = dist[i];
            }
         u = from[v];
         //insert the edge in spanning tree
         S[u][v] = dist[v];
         S[v][u] = dist[v];
         ne--;
         visited[v]=1;
         //updated the distance[] array
         for(i=1; i<n; i++)
            if(visited[i] == 0 && C[i][v] < dist[i]) {
               dist[i] = C[i][v];
               from[i] = v;
            }
         min_cost = min_cost + C[u][v];
      }
      return(min_cost);
   }
}
```

### 输出

```
Spanning tree: 
0 0 8 
0 0 13 
8 13 0 
Minimum cost = 26
```

```python
inf = 999999
MAX = 10
G = [
    [0, 19, 8],
    [21, 0, 13],
    [15, 18, 0]
]
S = [[0 for _ in range(MAX)] for _ in range(MAX)]
n = 3
def main():
    global n
    cost = prims()
    print("Spanning tree: ")
    for i in range(n):
        print()
        for j in range(n):
            print(S[i][j], end=" ")
    print("\nMinimum cost =", cost)
def prims():
    global n
    C = [[0 for _ in range(MAX)] for _ in range(MAX)]
    u, v = 0, 0
    min_dist = 0
    dist = [0 for _ in range(MAX)]
    from_ = [0 for _ in range(MAX)]
    visited = [0 for _ in range(MAX)]
    ne = 0
    min_cost = 0
    i = 0
    j = 0
    for i in range(n):
        for j in range(n):
            if G[i][j] == 0:
                C[i][j] = inf
            else:
                C[i][j] = G[i][j]
            S[i][j] = 0
    dist[0] = 0
    visited[0] = 1
    for i in range(1, n):
        dist[i] = C[0][i]
        from_[i] = 0
        visited[i] = 0
    min_cost = 0
    ne = n - 1
    while ne > 0:
        min_dist = inf
        for i in range(1, n):
            if visited[i] == 0 and dist[i] < min_dist:
                v = i
                min_dist = dist[i]
        u = from_[v]
        S[u][v] = dist[v]
        S[v][u] = dist[v]
        ne -= 1
        visited[v] = 1
        for i in range(n):
            if visited[i] == 0 and C[i][v] < dist[i]:
                dist[i] = C[i][v]
                from_[i] = v
        min_cost += C[u][v]
    return min_cost
#calling  the main() method
main()
```

```
Spanning tree: 
0 0 8 
0 0 13 
8 13 0 
Minimum cost = 26
```