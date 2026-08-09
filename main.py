from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

hostName = "localhost"
serverPort = 8080

class MyServer(BaseHTTPRequestHandler):
    """
        Специальный класс, который отвечает за
        обработку входящих запросов от клиентов
    """
    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        with open("contacts.html", "r", encoding="utf-8") as f:
            cont= f.read()
            self.wfile.write(cont.encode("utf-8"))

    def do_POST(self):
        """Метод обработки POST-запросов"""
        # Узнаём, сколько байт данных прислал браузер
        content_length = int(self.headers["Content-Length"])

        # Читаем эти байты из запроса
        post_data = self.rfile.read(content_length)

        # Превращаем байты в строку
        post_string = post_data.decode("utf-8")

        # Разбиваем строку вида "name=Ivan&email=..." на словарь
        data = parse_qs(post_string)

        # Достаём значения (parse_qs возвращает списки, берём первый элемент)
        name = data.get("name", [""])[0]
        email = data.get("email", [""])[0]
        message = data.get("message", [""])[0]

        # Выводим в консоль сервера
        print("=== POST получен ===")
        print(f"Имя: {name}")
        print(f"Email: {email}")
        print(f"Сообщение: {message}")

        # Отправляем браузеру простой ответ
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"<h1>Message sent!</h1><a href='/'>Go back</a>")


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")