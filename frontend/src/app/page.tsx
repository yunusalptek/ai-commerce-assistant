"use client";

import { useState } from "react";

type Product = {
  id: number;
  name: string;
  price: number;
  description: string;
  category: string;
  style: string;
  material: string;
  product_url: string;
};

export default function Home() {

  const [query, setQuery] = useState("");
  const [answer, setAnswer] = useState("");
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSearch() {
    setLoading(true);
    setError("");

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/chat?q=${encodeURIComponent(query)}`
      );

      if (!response.ok) {
        throw new Error("Network response was not ok");
      }

      const data = await response.json();

      setAnswer(data.answer);
      setProducts(data.products);
    } catch (err) {
      setError("Something went wrong");
    } finally {
      setLoading(false);
    }
  }
  
  return (
    <div className = "max-w-4xl mx-auto p-8">
      <h1>AI Commerce Assistant</h1>

      <input
        value = {query}
        onChange = {(e) => setQuery(e.target.value)}
        placeholder = "Ask for furniture recommendations"
      />

      <button onClick = {handleSearch}>Search</button>

      {loading && <p>Thinking...</p>}

      <p>{answer}</p>

      {products.map((product) => (
        <div key = {product.id}>
          <h3>{product.name}</h3>
          <p>${product.price}</p>
          <p>{product.description}</p>
        </div>
      ))}
    </div>
  );
}