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

type Message = {
  role: "user" | "assistant";
  content: string;
};

export default function Home() {

  const [query, setQuery] = useState("");
  const [answer, setAnswer] = useState("");
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);

  async function handleSearch() {
    setLoading(true);
    setError("");

    const userMessage: Message = {
      role: "user",
      content: query
    };

    setMessages((prev) => [
      ...prev,
      userMessage
    ]);
    
    try {
      const response = await fetch(
        `http://127.0.0.1:8000/chat?q=${encodeURIComponent(query)}`
      );

      if (!response.ok) {
        throw new Error("Network response was not ok");
      }

      const data = await response.json();

      const assistantMessage: Message = {
        role: "assistant",
        content: data.answer
      };

      setMessages((prev) => [
        ...prev,
        assistantMessage
      ]);

      setQuery("");

      setAnswer(data.answer);
      setProducts(data.products);
    } catch (err) {
      setError("Something went wrong");
    } finally {
      setLoading(false);
    }
  }
  
  return (
    <div className = "max-w-5xl mx-auto p-8">
      <h1 className = "text-4xl font-bold mb-6">
        AI Commerce Assistant
      </h1>

      <div className = "border rounded-lg p-4 mb-6 min-h-[300px]">
        {messages.map((message, index) => (

          <div
            key = {index}
            className = {
              message.role === "user"
                ? "text-right mb-4"
                : "text-left mb-4"
            }
          >

            <div
              className = {
                message.role === "user"
                  ? "inline-block bg-blue-100 p-3 rounded-lg"
                  : "inline-block bg-gray-100 p-3 rounded-lg"
              }
            >

              {message.content}

            </div>

          </div>

        ))}
      </div>

      <input
        value = {query}
        onChange = {(e) => setQuery(e.target.value)}
        onKeyDown = {(e) => {

          if (e.key === "Enter") {

            handleSearch();

          }

        }}
        placeholder = "Ask for furniture recommendations"
        className = "w-full border rounded-lg p-3 mb-4"
      />

      <button
        onClick = {handleSearch}
        className = "bg-black text-white px-6 py-3 rounded-lg"
      >Search</button>

      {loading && (
        
        <div className = "text-left">
          
          <div className = "inline-block bg-gray-100 p-3 rounded-lg">
            
            Thinking...

          </div>

        </div>

      )}

      {answer && (

        <div className = "border rounded-lg p-4 mt-6">

          <h2 className = "font-bold mb-2">
            AI Recommendation
          </h2>

          <p>{answer}</p>

        </div>
        
      )}

      <div className = "grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">

        {products.map((product) => (

          <div
            key = {product.id}
            className = "border rounded-lg p-4"
          >
            <h3 className = "font-bold">
              {product.name}
            </h3>

            <p className = "text-lg">
              ${product.price}
            </p>

            <p>
              {product.description}
            </p>

            <p className = "mt-2 text-sm">
              {product.style}
            </p>
          </div>

        ))}

      </div>
    </div>
  );
}