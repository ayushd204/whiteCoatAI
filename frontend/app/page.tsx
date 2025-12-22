"use client";

import { useState, useRef, useEffect } from "react";
import axios from "axios";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Card, CardContent } from "@/components/ui/card";
import { Avatar, AvatarFallback } from "@/components/ui/avatar";
import { Separator } from "@/components/ui/separator";
import { Send, Loader2, User, Bot } from "lucide-react";

interface Message {
  role: "user" | "assistant";
  content: string;
  timestamp: Date;
}

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [threadId] = useState<string>(() => `thread-${Date.now()}`);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || loading) return;

    const userMessage: Message = {
      role: "user",
      content: input,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setLoading(true);

    try {
      const response = await axios.post("http://localhost:8000/chat", {
        message: input,
        thread_id: threadId,
      });

      const assistantMessage: Message = {
        role: "assistant",
        content: response.data.response,
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error("Error sending message:", error);
      const errorMessage: Message = {
        role: "assistant",
        content: "Sorry, I encountered an error. Please try again.",
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-emerald-950 text-slate-50">
      {/* Header */}
      <header className="bg-slate-950/80 backdrop-blur-sm border-b border-emerald-900/40 shadow-sm">
        <div className="max-w-6xl mx-auto px-4 py-4 sm:px-6 lg:px-8">
          <div className="flex items-center gap-3">
            <div className="flex items-center justify-center w-11 h-11 rounded-xl border border-emerald-400/40 bg-slate-950/80 shadow-[0_0_40px_rgba(16,185,129,0.25)]">
              <span className="text-sm font-semibold tracking-[0.18em] text-emerald-300">
                WC
              </span>
            </div>
            <div>
              <h1 className="text-2xl font-semibold tracking-tight text-slate-50">
                WhiteCoat AI
              </h1>
              <p className="text-xs text-slate-400">
                Clinical-grade assistant for scheduling and patient queries
              </p>
            </div>
          </div>
        </div>
      </header>

      {/* Messages Area */}
      <ScrollArea className="flex-1 px-4 py-6">
        <div className="max-w-4xl mx-auto space-y-6">
          {messages.length === 0 && (
            <Card className="border border-emerald-900/50 bg-gradient-to-br from-slate-950/80 via-slate-900/80 to-emerald-950/80 shadow-[0_0_80px_rgba(16,185,129,0.25)]">
              <CardContent className="pt-6 pb-6 px-6 sm:px-10">
                <div className="space-y-4 text-left max-w-2xl mx-auto">
                  <p className="text-xs uppercase tracking-[0.2em] text-emerald-300/80">
                    Clinical assistant
                  </p>
                  <h2 className="text-2xl sm:text-3xl font-semibold text-slate-50">
                    Ask in your own words.{" "}
                    <span className="text-emerald-300">
                      I handle the admin.
                    </span>
                  </h2>
                  <p className="text-sm text-slate-300 leading-relaxed">
                    You can ask me to{" "}
                    <span className="font-medium text-emerald-200">
                      schedule or cancel appointments
                    </span>
                    ,{" "}
                    <span className="font-medium text-emerald-200">
                      check a clinician&apos;s availability
                    </span>
                    , or{" "}
                    <span className="font-medium text-emerald-200">
                      clarify non‑emergency medical questions
                    </span>
                    . Everything is kept in a single conversation thread.
                  </p>
                  <p className="text-xs text-slate-500 border-l border-emerald-600/60 pl-3">
                    This assistant is not a replacement for emergency services.
                    If you are experiencing a medical emergency, please contact
                    your local emergency number.
                  </p>
                </div>
              </CardContent>
            </Card>
          )}

          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex gap-4 ${
                message.role === "user" ? "justify-end" : "justify-start"
              }`}
            >
              {message.role === "assistant" && (
                <Avatar className="h-9 w-9 border border-emerald-500/40 bg-slate-900/80">
                  <AvatarFallback className="bg-slate-900 text-emerald-300 text-xs font-semibold">
                    <Bot className="w-5 h-5" />
                  </AvatarFallback>
                </Avatar>
              )}

              <Card
                className={`max-w-[80%] sm:max-w-[70%] ${
                  message.role === "user"
                    ? "bg-gradient-to-br from-emerald-500 to-emerald-600 text-slate-950 border-emerald-400/70 shadow-lg"
                    : "bg-slate-100 text-slate-900 border border-emerald-300/80 shadow-lg"
                }`}
              >
                <CardContent className="p-4">
                  <p
                    className={`whitespace-pre-wrap text-sm leading-relaxed ${
                      message.role === "user" ? "" : "text-slate-900"
                    }`}
                  >
                    {message.content}
                  </p>
                  <p
                    className={`text-xs mt-2 ${
                      message.role === "user"
                        ? "text-emerald-50/80"
                        : "text-slate-600"
                    }`}
                  >
                    {message.timestamp.toLocaleTimeString([], {
                      hour: "2-digit",
                      minute: "2-digit",
                    })}
                  </p>
                </CardContent>
              </Card>

              {message.role === "user" && (
                <Avatar className="h-9 w-9 border border-emerald-500/40 bg-slate-900/80">
                  <AvatarFallback className="bg-slate-900 text-emerald-300 text-xs font-semibold">
                    <User className="w-5 h-5" />
                  </AvatarFallback>
                </Avatar>
              )}
            </div>
          ))}

          {loading && (
            <div className="flex gap-4 justify-start">
              <Avatar className="h-9 w-9 border border-emerald-500/40 bg-slate-900/80">
                <AvatarFallback className="bg-slate-900 text-emerald-300 text-xs font-semibold">
                  <Bot className="w-5 h-5" />
                </AvatarFallback>
              </Avatar>
              <Card className="bg-slate-900/80 border border-slate-700/80 shadow-md">
                <CardContent className="p-4">
                  <div className="flex space-x-2">
                    <div className="w-2 h-2 bg-emerald-400 rounded-full animate-bounce"></div>
                    <div
                      className="w-2 h-2 bg-emerald-400 rounded-full animate-bounce"
                      style={{ animationDelay: "0.2s" }}
                    ></div>
                    <div
                      className="w-2 h-2 bg-emerald-400 rounded-full animate-bounce"
                      style={{ animationDelay: "0.4s" }}
                    ></div>
                  </div>
                </CardContent>
              </Card>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>
      </ScrollArea>

      <Separator className="bg-slate-800" />

      {/* Input Area */}
      <div className="bg-slate-950/90 backdrop-blur-sm border-t border-slate-800 px-4 py-4">
        <form onSubmit={sendMessage} className="max-w-4xl mx-auto">
          <div className="flex gap-2">
            <Input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask about appointments, availability, or medical information..."
              className="flex-1 border-slate-700 bg-slate-900/80 text-slate-50 placeholder:text-slate-500 focus:border-emerald-500 focus:ring-emerald-500"
              disabled={loading}
            />
            <Button
              type="submit"
              disabled={loading || !input.trim()}
              className="bg-gradient-to-r from-emerald-500 to-cyan-500 hover:from-emerald-400 hover:to-cyan-400 text-slate-950 shadow-lg px-6"
            >
              {loading ? (
                <Loader2 className="w-5 h-5 animate-spin" />
              ) : (
                <Send className="w-5 h-5" />
              )}
            </Button>
          </div>
        </form>
      </div>
    </div>
  );
}
