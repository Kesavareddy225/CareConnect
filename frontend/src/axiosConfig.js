// src/axiosConfig.js
import axios from "axios";

const axiosInstance = axios.create({
  baseURL: "http://localhost:5000", // your Flask backend URL
  withCredentials: true, // to support session cookies
});

export default axiosInstance;
