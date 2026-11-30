import asyncio
import socket

from run import run

# def async_request(host: str, port: int) -> asyncio.Future:
#     loop = asyncio.get_running_loop()  # 获取当前的事件循环
#     sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # 创建一个socket
#     sock.setblocking(False)  # 设置为非阻塞模式

#     fut = asyncio.Future()

#     async def connect():
#         try:
#             await loop.sock_connect(sock, (host, port))  # 内部自动适配平台
#             fut.set_result(sock)
#         except Exception as e:
#             fut.set_exception(e)

#     loop.create_task(connect())
#     return fut


def async_connect(host: str, port: int) -> asyncio.Future:
    loop = asyncio.get_running_loop()  # 获取当前的事件循环
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # 创建一个socket
    sock.setblocking(False)  # 设置为非阻塞模式

    fut = asyncio.Future()

    async def connect():
        try:
            # Windows 的 ProactorEventLoop 底层调用 ConnectEx，只接受数字 IP，不解析主机名
            infos = await loop.getaddrinfo(
                host, port, family=socket.AF_INET, type=socket.SOCK_STREAM
            )
            print("infos", infos)

            addr = infos[0][4]  # 解析后的 (ip, port)
            await loop.sock_connect(sock, addr)  # 内部自动适配平台
            print("connect success")
            fut.set_result(sock)
        except Exception as e:
            print("connect failed")
            fut.set_exception(e)

    loop.create_task(connect())
    return fut


def async_read(sock: socket.socket, host: str, port: int, path: str) -> asyncio.Future:
    loop = asyncio.get_running_loop()
    fut = asyncio.Future()
    sock.setblocking(False)

    async def read():
        try:
            req = (
                f"GET {path} HTTP/1.1\r\n"
                f"Host: {host}:{port}\r\n"
                "Connection: close\r\n"
                "\r\n"
            )
            # Proactor 没有 add_reader/add_writer，直接 await 异步 IO，完成后协程再往下走
            await loop.sock_sendall(sock, req.encode())  # 内部循环直到全部发完
            data = b""
            while chunk := await loop.sock_recv(sock, 4096):  # 对端关闭时返回 b""
                data += chunk
            fut.set_result(data.decode())
        except Exception as e:
            fut.set_exception(e)

    loop.create_task(read())
    return fut


def async_request(host: str, port: int, path: str) -> asyncio.Future:
    fut = asyncio.Future()

    def on_response(rf: asyncio.Future) -> None:  # 读取完成
        # 读取完成后，将结果设置为fut
        try:
            fut.set_result(rf.result())
        except Exception as e:
            fut.set_exception(e)

    def on_connected(f: asyncio.Future) -> None:  # 连接完成
        try:
            sock = f.result()
        except Exception as e:
            fut.set_exception(e)
            return
        read_fut = async_read(sock, host, port, path)
        read_fut.add_done_callback(on_response)

    # 和服务器建立socket连接，返回socket的Future对象
    connect_fut = async_connect(host, port)
    # 连接完成后，on_connected请求并读取响应
    connect_fut.add_done_callback(on_connected)
    return fut


def main() -> None:
    def on_response(f: asyncio.Future) -> None:
        try:
            print(f.result())
        except Exception as e:
            print(f"Request failed: {e}")
        finally:
            asyncio.get_running_loop().stop()  # 处理完停止事件循环，程序才能退出

    host = "localhost"
    port = 8088
    async_request(host, port, "/index.html").add_done_callback(on_response)


run(main)


# async def main():
#     print("start")
#     await asyncio.sleep(1)  # 挂起后等待被调度


# # main()  # ❌ 没有循环驱动，什么都不会发生
# asyncio.run(main())  # ✅ run() 创建循环、驱动协程、关闭循环
