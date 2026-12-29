**网络与HTTP（同源策略、CORS与小结）**

·

**Origin(源)**

两个 URI 属于同一个源，当且仅当它们的 scheme、host、port 相同。

    example.com 和 www.example.com：不同源，因为 host 不同;
    http://example.com 和 https://example.com：不同源因为 scheme 不同

（路径）

·

**同源策略（SOP）**

一个 URI 取得的内容，只有在它和另一个 URI 属于同一个源时，才能访问那个 URI 所关联的对象。它是浏览器的安全隔离模型/安全机制，用来防止恶意网站通过用户浏览器读取另一个网站的数据。

注意：

1.同源策略主要限制读取和交互；

2.跨源加载图片、脚本、表单，或向其他源发送某些请求，并不一定被禁止。（这就是 CSRF 存在的原因）；

3.同源策略由浏览器执行。

·

**CORS（跨源资源共享）**

CORS 是一种基于 HTTP 头字段的机制，允许服务器声明：除自身源之外，浏览器可以加载哪些其它源（域、scheme 或端口）的资源。它和同源策略的关系是：

    1.同源策略是浏览器的默认限制；
    2.CORS 是服务器明确授权、浏览器再允许的受控放宽，它并没有关闭同源策略；
    3.有些跨源请求会先发送一个 OPTIONS 预检请求，服务器返回允许的方法和头字段后，浏览器才发送实际请求；
    4.常见响应头有 Access-Control-Allow-Origin、Access-Control-Allow-Methods、Access-Control-Allow-Headers
    5.curl不是浏览器，不执行CORS，所以curl能拿到响应不代表浏览器中的跨源请求被允许。

注意：CORS = 跨源资源共享，并非“跨站资源共享”，源由“scheme”“host”“port”组成。

·

错点小结：

**1.访问网站时的四个主要步骤：**

 DNS解析 → TCP 三次握手 → TLS 握手 → HTTP 请求与响应。

**2.请求行与 origin 的三个误区分点**

请求行是：方法+目标路径+HTTP版本

origin是：scheme+host+port

**3.Cookie 与Session的区别**

前者是存在用户代理（浏览器）上的状态数据；

后者是服务端维护的会话状态

**4.HttpOnly、Secure、SameSite各降低什么风险**

第一个限制的是浏览器的非 HTTP API（例如 JavaScript 的 document.cookie）访问该 Cookie,降低XSS窃取Cookie的风险；

第二个限制为安全信道；

第三个降低CSRF风险。

**5.关于“同一路径”的错误表述**

应表述为 scheme、host、port相同。路径（path）不参与origin比较。

**6.同源策略主要防什么**

主要不是防CSRF，而是限制浏览器中跨源读取、访问和交互；跨源请求仍可能发出。
