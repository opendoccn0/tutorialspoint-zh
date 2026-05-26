# RESTful Web 服务 - 方法

正如我们到目前为止所讨论的，RESTful Web 服务大量使用 HTTP 动词来确定要对指定资源执行的操作。下表列出了 HTTP 动词的常见用法示例。

| HTTP方法 | GET |
| 统一资源标识符 | `http://localhost:8080/UserManagement/rest/UserService/users` |
| 操作 | 获取用户列表 |
| 操作类型 | 只读 |

| HTTP方法 | GET |
| 统一资源标识符 | `http://localhost:8080/UserManagement/rest/UserService/users/1` |
| 操作 | 获取Id为1的用户 |
| 操作类型 | 只读 |

| HTTP方法 | POST |
| 统一资源标识符 | `http://localhost:8080/UserManagement/rest/UserService/users/2` |
| 操作 | 插入 ID 为 2 的用户 |
| 操作类型 | 非幂等 |

| HTTP方法 | PUT |
| 统一资源标识符 | `http://localhost:8080/UserManagement/rest/UserService/users/2` |
| 操作 | 使用 ID 2 更新用户 |
| 操作类型 | 幂等 |

| HTTP方法 | DELETE |
| 统一资源标识符 | `http://localhost:8080/UserManagement/rest/UserService/users/1` |
| 操作 | 删除 ID 为 1 的用户 |
| 操作类型 | 幂等 |

| HTTP方法 | OPTIONS |
| 统一资源标识符 | `http://localhost:8080/UserManagement/rest/UserService/users` |
| 操作 | 列出Web服务中支持的操作 |
| 操作类型 | 只读 |

| HTTP方法 | HEAD |
| 统一资源标识符 | `http://localhost:8080/UserManagement/rest/UserService/users` |
| 操作 | 仅返回 HTTP 标头，不返回正文 |
| 操作类型 | 只读 |

以下是需要考虑的要点：

*   GET 操作是只读的并且是安全的。
*   PUT 和 DELETE 操作是幂等的，这意味着无论调用这些操作多少次，它们的结果始终相同。
*   PUT 和 POST 操作几乎相同，区别仅在于结果，其中 PUT 操作是幂等的，而 POST 操作会导致不同的结果。

## 例子

让我们更新[RESTful Web 服务 - 第一个应用程序](/restful/restful_first_application.htm)教程中创建的示例，以创建一个可以执行 CRUD（创建、读取、更新、删除）操作的 Web 服务。为简单起见，我们使用文件 I/O 来代替数据库操作。

更新`com.tutorialspoint`包下的`UserService.java`、`User.java`、`UserDao.java`文件。

*User.java*

```java
package com.tutorialspoint;

import java.io.Serializable;

import javax.xml.bind.annotation.XmlElement;
import javax.xml.bind.annotation.XmlRootElement;
@XmlRootElement(name = "user")
public class User implements Serializable {

private static final long serialVersionUID = 1L;
   private int id;
   private String name;
   private String profession;

public User(){}

public User(int id, String name, String profession){
      this.id = id;
      this.name = name;
      this.profession = profession;
   }

public int getId() {
      return id;
   }
   @XmlElement
   public void setId(int id) {
      this.id = id;
   }
   public String getName() {
      return name;
   }
   @XmlElement
      public void setName(String name) {
      this.name = name;
   }
   public String getProfession() {
      return profession;
   }
   @XmlElement
   public void setProfession(String profession) {
      this.profession = profession;
   }

@Override
   public boolean equals(Object object){
      if(object == null){
         return false;
      }else if(!(object instanceof User)){
         return false;
      }else {
         User user = (User)object;
         if(id == user.getId()
            && name.equals(user.getName())
            && profession.equals(user.getProfession())
         ){
            return true;
         }			
      }
      return false;
   }	
}
```

*UserDao.java*

```java
package com.tutorialspoint;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileNotFoundException;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.util.ArrayList;
import java.util.List;

public class UserDao {
   public List<User> getAllUsers(){
      List<User> userList = null;
      try {
         File file = new File("Users.dat");
         if (!file.exists()) {
            User user = new User(1, "Mahesh", "Teacher");
            userList = new ArrayList<User>();
            userList.add(user);
            saveUserList(userList);		
         }
         else{
            FileInputStream fis = new FileInputStream(file);
            ObjectInputStream ois = new ObjectInputStream(fis);
            userList = (List<User>) ois.readObject();
            ois.close();
         }
      } catch (IOException e) {
         e.printStackTrace();
      } catch (ClassNotFoundException e) {
         e.printStackTrace();
      }		
      return userList;
   }

public User getUser(int id){
      List<User> users = getAllUsers();

for(User user: users){
         if(user.getId() == id){
            return user;
         }
      }
      return null;
   }
```

# 用户服务.java

```java
package com.tutorialspoint;

import java.io.IOException;
import java.util.List;

import javax.servlet.http.HttpServletResponse;
import javax.ws.rs.Consumes;
import javax.ws.rs.DELETE;
import javax.ws.rs.FormParam;
import javax.ws.rs.GET;
import javax.ws.rs.OPTIONS;
import javax.ws.rs.POST;
import javax.ws.rs.PUT;
import javax.ws.rs.Path;
import javax.ws.rs.PathParam;
import javax.ws.rs.Produces;
import javax.ws.rs.core.Context;
import javax.ws.rs.core.MediaType;

@Path("/UserService")
public class UserService {

    UserDao userDao = new UserDao();
    private static final String SUCCESS_RESULT="<result>success</result>";
    private static final String FAILURE_RESULT="<result>failure</result>";

    public int addUser(User pUser){
        List<User> userList = getAllUsers();
        boolean userExists = false;
        for(User user: userList){
            if(user.getId() == pUser.getId()){
                userExists = true;
                break;
            }
        }
        if(!userExists){
            userList.add(pUser);
            saveUserList(userList);
            return 1;
        }
        return 0;
    }

    public int updateUser(User pUser){
        List<User> userList = getAllUsers();
        for(User user: userList){
            if(user.getId() == pUser.getId()){
                int index = userList.indexOf(user);
                userList.set(index, pUser);
                saveUserList(userList);
                return 1;
            }
        }
        return 0;
    }

    public int deleteUser(int id){
        List<User> userList = getAllUsers();
        for(User user: userList){
            if(user.getId() == id){
                int index = userList.indexOf(user);
                userList.remove(index);
                saveUserList(userList);
                return 1;
            }
        }
        return 0;
    }

    private void saveUserList(List<User> userList){
        try {
            File file = new File("Users.dat");
            FileOutputStream fos;
            fos = new FileOutputStream(file);
            ObjectOutputStream oos = new ObjectOutputStream(fos);
            oos.writeObject(userList);
            oos.close();
        } catch (FileNotFoundException e) {
            e.printStackTrace();
        } catch (IOException e) {
            e.printStackTrace();
        }
    }

    @GET
    @Path("/users")
    @Produces(MediaType.APPLICATION_XML)
    public List<User> getUsers(){
        return userDao.getAllUsers();
    }

    @GET
    @Path("/users/{userid}")
    @Produces(MediaType.APPLICATION_XML)
    public User getUser(@PathParam("userid") int userid){
        return userDao.getUser(userid);
    }

    @POST
    @Path("/users")
    @Produces(MediaType.APPLICATION_XML)
    @Consumes(MediaType.APPLICATION_FORM_URLENCODED)
    public String createUser(@FormParam("id") int id,
        @FormParam("name") String name,
        @FormParam("profession") String profession,
        @Context HttpServletResponse servletResponse) throws IOException{
        User user = new User(id, name, profession);
        int result = userDao.addUser(user);
        if(result == 1){
            return SUCCESS_RESULT;
        }
        return FAILURE_RESULT;
    }

    @PUT
    @Path("/users")
    @Produces(MediaType.APPLICATION_XML)
    @Consumes(MediaType.APPLICATION_FORM_URLENCODED)
    public String updateUser(@FormParam("id") int id,
        @FormParam("name") String name,
        @FormParam("profession") String profession,
        @Context HttpServletResponse servletResponse) throws IOException{
        User user = new User(id, name, profession);
        int result = userDao.updateUser(user);
        if(result == 1){
            return SUCCESS_RESULT;
        }
        return FAILURE_RESULT;
    }

    @DELETE
    @Path("/users/{userid}")
    @Produces(MediaType.APPLICATION_XML)
    public String deleteUser(@PathParam("userid") int userid){
        int result = userDao.deleteUser(userid);
        if(result == 1){
            return SUCCESS_RESULT;
        }
        return FAILURE_RESULT;
    }

    @OPTIONS
    @Path("/users")
    @Produces(MediaType.APPLICATION_XML)
    public String getSupportedOperations(){
        return "<operations>GET, PUT, POST, DELETE</operations>";
    }
}
```

现在使用 Eclipse，将应用程序导出为 war 文件并将其部署在 tomcat 中。要使用 eclipse 创建 WAR 文件，请遵循选项`文件`->`导出`->`Web`>`War 文件`，最后选择项目 UserManagement 和目标文件夹。要在Tomcat中部署war文件，请将`UserManagement.war`放在`Tomcat安装目录`>`webapps`目录中并启动Tomcat。

# 测试网络服务

Jersey 提供 API 来创建 Web 服务客户端来测试 Web 服务。我们在同一项目的 `com.tutorialspoint` 包下创建了一个示例测试类`WebServiceTester.java`。

```java
package com.tutorialspoint;

import java.util.List;

import javax.ws.rs.client.Client;
import javax.ws.rs.client.ClientBuilder;
import javax.ws.rs.client.Entity;
import javax.ws.rs.core.Form;
import javax.ws.rs.core.GenericType;
import javax.ws.rs.core.MediaType;

public class WebServiceTester  {

    private Client client;
    private String REST_SERVICE_URL = "http://localhost:8080/UserManagement/rest/UserService/users";
    private static final String SUCCESS_RESULT="<result>success</result>";
    private static final String PASS = "pass";
    private static final String FAIL = "fail";

    private void init(){
        this.client = ClientBuilder.newClient();
    }

    public static void main(String[] args){
        WebServiceTester tester = new WebServiceTester();
        //initialize the tester
        tester.init();
        //test get all users Web Service Method
        tester.testGetAllUsers();
        //test get user Web Service Method
        tester.testGetUser();
        //test update user Web Service Method
        tester.testUpdateUser();
        //test add user Web Service Method
        tester.testAddUser();
        //test delete user Web Service Method
        tester.testDeleteUser();
    }
    //Test: Get list of all users
    //Test: Check if list is not empty
    private void testGetAllUsers(){
        GenericType<List<User>> list = new GenericType<List<User>>() {};
        List<User> users = client
            .target(REST_SERVICE_URL)
            .request(MediaType.APPLICATION_XML)
            .get(list);
        String result = PASS;
        if(users.isEmpty()){
            result = FAIL;
        }
        System.out.println("Test case name: testGetAllUsers, Result: " + result );
    }
    //Test: Get User of id 1
    //Test: Check if user is same as sample user
    private void testGetUser(){
        User sampleUser = new User();
        sampleUser.setId(1);
        User user = client
            .target(REST_SERVICE_URL)
            .path("/{userid}")
            .resolveTemplate("userid", 1)
            .request(MediaType.APPLICATION_XML)
            .get(User.class);
        String result = FAIL;
        if(sampleUser != null && sampleUser.getId() == user.getId()){
            result = PASS;
        }
        System.out.println("Test case name: testGetUser, Result: " + result );
    }
    //Test: Update User of id 1
    //Test: Check if result is success XML.
    private void testUpdateUser(){
        Form form = new Form();
        form.param("id", "1");
        form.param("name", "suresh");
        form.param("profession", "clerk");
        String callResult = client
            .target(REST_SERVICE_URL)
            .request(MediaType.APPLICATION_XML)
            .put(Entity.entity(form,
                MediaType.APPLICATION_FORM_URLENCODED_TYPE),
                String.class);
        String result = PASS;
        if(!SUCCESS_RESULT.equals(callResult)){
            result = FAIL;
        }
        System.out.println("Test case name: testUpdateUser, Result: " + result );
    }
    //Test: Add User of id 2
    //Test: Check if result is success XML.
    private void testAddUser(){
        Form form = new Form();
        form.param("id", "2");
        form.param("name", "naresh");
        form.param("profession", "clerk");
        String callResult = client
            .target(REST_SERVICE_URL)
            .request(MediaType.APPLICATION_XML)
            .post(Entity.entity(form,
                MediaType.APPLICATION_FORM_URLENCODED_TYPE),
                String.class);
        String result = PASS;
        if(!SUCCESS_RESULT.equals(callResult)){
            result = FAIL;
        }
```

```java
System.out.println("Test case name: testAddUser, Result: " + result );
   }
   //Test: Delete User of id 2
   //Test: Check if result is success XML.
   private void testDeleteUser(){
      String callResult = client
         .target(REST_SERVICE_URL)
         .path("/{userid}")
         .resolveTemplate("userid", 2)
         .request(MediaType.APPLICATION_XML)
         .delete(String.class);

      String result = PASS;
      if(!SUCCESS_RESULT.equals(callResult)){
         result = FAIL;
      }

      System.out.println("Test case name: testDeleteUser, Result: " + result );
   }
}
```

现在使用`Eclipse`运行测试器。右键单击该文件，然后选择`Run as -> Java Application`选项。您将在`Eclipse`控制台中看到以下结果 -

```
Test case name: testGetAllUsers, Result: pass
Test case name: testGetUser, Result: pass
Test case name: testUpdateUser, Result: pass
Test case name: testAddUser, Result: pass
Test case name: testDeleteUser, Result: pass
```