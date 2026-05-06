import { useState, useContext } from "react";
import API from "../api/axios";
import { AuthContext } from "../context/AuthContext";

function Login() {

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const { login } = useContext(AuthContext);

  const handleLogin = async () => {

  try {

    const res = await API.post(
      "/login",
      {},
      {
        params: {
          email: email,
          password: password,
        },
      }
    );

    login(res.data.token);

    alert("Login successful");

    window.location.href = "/home";

  } catch (err) {
    console.log(err);
    alert("Login failed");
  }
};

  return (
    <div>

      <h1>Login</h1>

      <input
        placeholder="Email"
        onChange={(e) => setEmail(e.target.value)}
      />

      <input
        type="password"
        placeholder="Password"
        onChange={(e) => setPassword(e.target.value)}
      />

      <button onClick={handleLogin}>
        Login
      </button>

    </div>
  );
}

export default Login;
