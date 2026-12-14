# Appliance E-Commerce AI Voice Assistant - Live Demo

## What it does
A multi-agent voice/text assistant for home-appliance e-commerce covering:

- Product policy & FAQs (RAG grounded in 28 real KB documents)
- Order tracking (live Django REST APIs, gated by customer verification)
- Service ticket creation (in-warranty + out-of-warranty, idempotent)
- Voice input/output (Groq Whisper STT + edge-tts TTS)

## Architecture
- FastAPI + LangGraph multi-agent runtime (supervisor routes to order / policy / service)
- RAG: dual-store ChromaDB (recursive + semantic chunks), BGE-M3 local embeddings, RRF hybrid retrieval
- Django REST transactional backend on PostgreSQL (customers / orders / warranties / service-requests)
- LangGraph Postgres checkpointer for per-thread durable slots (is_verified, customer_id, order_id, asset_id, pending_ticket)
- Guardrails: input injection/scope filter, customer verification per VEY-VER-005, output PII masking + out-of-warranty cost block
- LLM: openai/gpt-oss-120b (supervisor + service agent) and openai/gpt-oss-20b (order + policy agents) via Groq

## Live demo commands

### 1) Policy question (RAG)
    curl -X POST http://localhost:8100/chat -H "Content-Type: application/json" -d "{\"thread_id\":\"demo1\",\"message\":\"What is the refund policy?\"}"

### 2) Order tracking (verification then Django API)
    curl -X POST http://localhost:8100/chat -H "Content-Type: application/json" -d "{\"thread_id\":\"demo2\",\"message\":\"My phone is +919800000001\"}"
    curl -X POST http://localhost:8100/chat -H "Content-Type: application/json" -d "{\"thread_id\":\"demo2\",\"message\":\"Where is my order ORD-9081?\"}"

### 3) Service ticket (out-of-warranty with cost guardrail)
    curl -X POST http://localhost:8100/chat -H "Content-Type: application/json" -d "{\"thread_id\":\"demo3\",\"message\":\"My phone is +919800000003, my washing machine is not spinning\"}"

### 4) Voice round-trip
    curl -X POST http://localhost:8100/chat/voice -F "thread_id=voice-demo" -F "audio=@sample.wav"

## Sample test data
- demo/scenarios.json - 7 showcase scenarios (run: python demo/run_demo.py)
- evaluations/benchmark_dataset/01_policy_benchmark.json - 8 policy Q&A with ground truth
- evaluations/benchmark_dataset/02_order_benchmark.json - 4 order scenarios
- evaluations/benchmark_dataset/03_service_benchmark.json - 3 service scenarios
- evaluations/benchmark_dataset/04_guardrails_benchmark.json - 4 guardrail cases
- Run all: python scripts/run_benchmark.py

## Tech stack
FastAPI, LangGraph, ChromaDB, BGE-M3, Django REST, PostgreSQL, Groq, Whisper, edge-tts, Python 3.11
