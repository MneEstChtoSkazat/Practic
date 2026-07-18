FROM python:3.10-slim

WORKDIR /app

# Установка зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копирование исходного кода
COPY . .

# Установка пакета в режиме разработки
RUN pip install -e .

# По умолчанию анализируется директория /data, куда монтируется проект
ENTRYPOINT ["analyze-code"]
CMD ["/data"]