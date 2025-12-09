🚀 GreenAPI Integration Project
FastAPI Backend • React Frontend • Docker Compose

Этот проект - одностраничный сайт для работы с GreenAPI (WhatsApp API)

📦 Стек технологий

FastAPI - backend (python 3.9)

React - frontend (javascript)

nginx - proxy server

docker compose - единая среда сборки и запуска

🧩 Возможности проекта

Проект реализует интеграцию с основными методами GreenAPI:

getSettings - Получение настроек вашего WhatsApp-инстанса
 
getStateInstance -  Получение актуального состояния инстанса

sendMessage - Отправка текстового сообщения на заданный номер WhatsApp.

sendFileByUrl - Отправка файла с помощью url

🐳 Запуск в Docker

Проект разворачивается одной командой:

docker compose up --build -d