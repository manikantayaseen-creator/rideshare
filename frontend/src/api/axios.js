import axios from "axios";

const API = axios.create({
  baseURL: "https://student-rideshare-o2fu.onrender.com",
});

export default API;
