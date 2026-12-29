**网络与HTTP（HTTP 通信与会话基础）**

·

**IP地址**    // 标识哪台主机/哪个接口

**端口**    // 标识主机上的哪个服务

**Socket（套接字）**    // `IP:端口`的组合

`

**TCP 和 UDP**

TCP    ：面向连接、可靠、按顺序传输。浏览器访问网页通常用 TCP 。

UDP    ：无连接，不保证送达和顺序，速度快，适合 DNS 查询、实时音视频等。

    TCP 建立连接前的“三次握手”：
    客户端发送 SYN;
    服务端返回 SYN-ACK;
    客户算发送 ACK
    
    三次握手成功后，客户端和服务端才开始传输 HTTP 等协议的数据。
    Connected ... port 数字  是 TCP 已连接的标志

注意：`ping`使用的是 ICMP ,不是 TCP 。所以ping通不代表端口一定开放，ping不通也不代表网站打不开（可能是 ICMP 被防火墙过滤，而 TCP 的端口仍可能正常提供服务）

·

**HTTP：请求与响应**

    HTTP 是用于分布式、协作式、超文本信息系统的一种无状态应用层协议（超文本传输协议）。

它的基本模式是：客户端发送一个请求，服务器返回一个响应。**一个 HTTP 请求通常像这样：**

    GET /index.html HTTP/1.1
    Host:exanple.com
    User-Agent:curl/8.x
    Accept:*/*

理解：

`GET /index.html HTTP/1.1`：请求行。它包含三部分：方法、路径和HTTP版本；

`Host:example.com`：目标主机名；

`User-Agent`：客户端信息，例如 curl 或浏览器；

`Accept`：能接受什么类型的内容。

请求头和请求体之间通常有一个空行；POST 请求的数据会在空行之后。

**一个响应通常像这样：**

    HTTP/1.1 200 OK
    Content-Type:text/html:charset=UTF-8
    Content-Length:1256
    
    <html> ... </html>

理解：第一行是状态行，其中 200 OK 是状态码和原因短语。

`>`开头的行：客户端发出的请求；

`<`开头的行：服务端返回的响应；

·

**HTTP 与 stateless**

   stateless(无状态)的意思是：每个 HTTP 请求彼此独立，服务器默认不会记得上一个请求是谁。无状态描述的是协议自身的行为，不代表服务器不能通过其他机制维护应用状态。

**Cookie / Set-Cookie**

    HTTP 服务器可用 Set-Cookie 响应头，把“名称=值”及元数据交给用户代理（通常是浏览器）；用户代理之后会在请求中用 Cookie 请求头把这些内容送回服务器。

   `Set-Cookie` 是响应头，由服务器发给用户代理；

   `Cookie` 是请求头，用户代理在后续请求中把它发回服务器；

   `origin server` 源服务器；

   `user agent` 用户代理（浏览器就是用户代理的一种）

**Authentication / Authorization**

   分别是认证和授权。

   前者是验证用户、进程或设备的身份，通常是访问系统资源的前提；

   后者是授予某个系统实体访问某个系统资源的权利或权限。











附：

**1.常见端口：**

22    // SSH

53    // DNS

80    // HTTP

443    // HTTPS

**2.常见（请求）方法：**

`GET`：获取资源；

`POST`：提交数据，数据通常放在请求体(body)中；

`PUT`、`PATCH`、`DELETE`：更新或删除资源。

**3.常见状态码分类：**

`2xx`：成功

`3xx`：重定向

`4xx`：客户端错误：

   `401 Unauthorized`：尚未通过身份认证，常见情况是未登录、登录失效、token

   无效；

   `403 Forbidden`：已通过身份认证，但没有权限；

   `404 Not Found`：资源不存在；

`5xx`：服务器错误，例如`500 Internal Server Error`

（`Authentication`=你是谁；`Authorization`=你能做什么）

**4.常见响应头：**

`Content-Type`：响应内容类型，如`text/html`、`application/json`；

`Content-Length`：响应体长度；

`Set-Cookie`：服务器让浏览器保存 Cookie；

`Location`：重定向时告诉浏览器新地址；

`Server`：服务器软件信息，可能暴露产品类型和版本。

**5.三个常见安全属性（cookie 属性）：**

`HttpOnly`：限制为通过 HTTP 请求使用。浏览器 JavaScript 不能通过`document.cookie`读取这个 Cookie，降低XSS偷走会话的风险；

`Secure`：这个 Cookie 只通过 HTTPS 发送，避免明文 HTTP 被窃听；

`SameSite`：限制跨站请求时是否发送这个 Cookie，降低 CSRF(跨站请求伪造)风险。

    例如：Set-Cookie: session_id=abc123;HttpOnly;Secure;SameSie=Lax
    ·JavaScript 读不到它；
    ·只在 HTTPS 下发送；
    ·跨站请求时，是否发送受 SameSite 限制。


