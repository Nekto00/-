from http.server import HTTPServer, BaseHTTPRequestHandler


class ContactHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Читаем HTML файл с контактами
        try:
            with open('contacts.html', 'r', encoding='utf-8') as file:
                html_content = file.read()

            # Устанавливаем заголовки ответа
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()

            # Отправляем HTML содержимое
            self.wfile.write(html_content.encode('utf-8'))

        except FileNotFoundError:
            self.send_error(404, "File not found")
        except Exception as e:
            self.send_error(500, f"Server error: {str(e)}")


def run_server():
    # Настройки сервера
    host = 'localhost'
    port = 8000

    # Создаем и запускаем сервер
    server = HTTPServer((host, port), ContactHandler)
    print(f"Server running on http://{host}:{port}")
    print("Press Ctrl+C to stop the server")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.server_close()


if __name__ == '__main__':
    run_server()