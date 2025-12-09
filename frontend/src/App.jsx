import React, { useState } from "react";
import axios from "axios";
import "./styles.css";

function App() {
  const [idInstance, setIdInstance] = useState("");
  const [apiToken, setApiToken] = useState("");

  const [responseData, setResponseData] = useState({});
  const [phoneNumber, setPhoneNumber] = useState("");
  const [message, setMessage] = useState("");
  const [fileUrl, setFileUrl] = useState("");

  const handleGet = async (endpoint) => {
    try {
      const res = await axios.get(`http://localhost:8080/${endpoint}`, {
        params: { id_instance: idInstance, api_token_instance: apiToken },
      });
      setResponseData(res.data);
    } catch (err) {
      setResponseData({ error: err.message });
    }
  };

  const handleSendMessage = async () => {
    try {
      const res = await axios.post(
        `http://localhost:8080/send_message`,
        { phone_number: phoneNumber, message },
        { params: { id_instance: idInstance, api_token_instance: apiToken } }
      );
      setResponseData(res.data);
    } catch (err) {
      setResponseData({ error: err.message });
    }
  };

  const handleSendFile = async () => {
    try {
      const res = await axios.post(
        `http://localhost:8080/send_file_by_url`,
        { phone_number: phoneNumber, url_file: fileUrl },
        { params: { id_instance: idInstance, api_token_instance: apiToken } }
      );
      setResponseData(res.data);
    } catch (err) {
      setResponseData({ error: err.message });
    }
  };

  return (
    <div className="container">
      <div className="left">
        <h1 className="title">GreenAPI</h1>

        <input
          placeholder="iDInstance"
          value={idInstance}
          onChange={(e) => setIdInstance(e.target.value)}
        />
        <input
          placeholder="ApiTokenInstance"
          value={apiToken}
          onChange={(e) => setApiToken(e.target.value)}
        />

        <button onClick={() => handleGet("get_settings")}>Получить Settings</button>
        <button onClick={() => handleGet("get_state_instance")}>Получить StateInstance</button>

        <input
          placeholder="Введите номер телефона"
          value={phoneNumber}
          onChange={(e) => setPhoneNumber(e.target.value)}
        />
        <input
          placeholder="Введите сообщение"
          value={message}
          onChange={(e) => setMessage(e.target.value)}
        />
        <button onClick={handleSendMessage}>Отправить сообщение</button>

        <input
          placeholder="Введите номер телефона"
          value={phoneNumber}
          onChange={(e) => setPhoneNumber(e.target.value)}
        />
        <input
          placeholder="Вставьте ссылку файла"
          value={fileUrl}
          onChange={(e) => setFileUrl(e.target.value)}
        />
        <button onClick={handleSendFile}>Отправить</button>
      </div>

      <div className="right">
        <h2>Ответ</h2>
        <pre>{JSON.stringify(responseData, null, 2)}</pre>
      </div>
    </div>
  );
}

export default App;
