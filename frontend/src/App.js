import React, { useState } from "react";
import "./App.css";

function App() {
  // -------- Price Prediction State --------
  const [houseData, setHouseData] = useState({
    house_age: "",
    distance_to_city_center: "",
    rooms: "",
    bathrooms: "",
    area_sqm: ""
  });

  const [price, setPrice] = useState(null);

  // -------- Policy Q&A State --------
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  // -------- Handle Input Change --------
  const handleChange = (e) => {
    setHouseData({
      ...houseData,
      [e.target.name]: e.target.value
    });
  };

  // -------- Call Predict API --------
  const predictPrice = async () => {
    const response = await fetch("http://localhost:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        house_age: Number(houseData.house_age),
        distance_to_city_center: Number(houseData.distance_to_city_center),
        rooms: Number(houseData.rooms),
        bathrooms: Number(houseData.bathrooms),
        area_sqm: Number(houseData.area_sqm)
      })
    });

    const data = await response.json();
    setPrice(data.predicted_price);
  };

  // -------- Call Policy API --------
  const askPolicy = async () => {
    const response = await fetch("http://localhost:8000/policy", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question })
    });

    const data = await response.json();
    setAnswer(data.answer);
  };

  return (
    <div className="container">
      <h1>AI House & Policy Assistant</h1>

      {/* ---------------- Price Prediction ---------------- */}
      <div className="card">
        <h2>House Price Prediction</h2>

        <input name="house_age" placeholder="House age" onChange={handleChange} />
        <input name="distance_to_city_center" placeholder="Distance to city center" onChange={handleChange} />
        <input name="rooms" placeholder="Rooms" onChange={handleChange} />
        <input name="bathrooms" placeholder="Bathrooms" onChange={handleChange} />
        <input name="area_sqm" placeholder="Area (sqm)" onChange={handleChange} />

        <button onClick={predictPrice}>Predict Price</button>

        {price && <p className="result">Predicted Price: ${price}</p>}
      </div>

      {/* ---------------- Policy Q&A ---------------- */}
      <div className="card">
        <h2>Tax / Policy Question</h2>

        <input
          placeholder="Ask a policy question"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
        />

        <button onClick={askPolicy}>Ask</button>

        {answer && <p className="result">{answer}</p>}
      </div>
    </div>
  );
}

export default App;
