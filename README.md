

# AI Support Agent — Agentic AI Hackathon 2026

# Overview

This project implements a Production-Grade Agentic AI Support System that autonomously:

Plans multi-step workflows
Executes tools dynamically
Handles failures with retries
Escalates when needed
Maintains audit logs
Uses dead-letter queues
Processes tickets concurrently
Provides real-time UI monitoring

This is not a demo — it's a real-world AI agent architecture.


### Features------------------

# Agentic Planning

The agent dynamically plans execution steps based on ticket intent:

Refund requests
Order status queries
Product queries
Delivery issues
Unknown queries


# Multi-Tool Execution

Agent calls multiple tools:

get_customer
get_order
check_refund_eligibility
issue_refund
send_reply
search_knowledge_base
get_product
escalate

# Retry Logic
3 retries
Exponential backoff
Failure recovery

# Dead Letter Queue

Failed tickets stored in:

logs/dead_letter_queue.json

# Audit Logging

Every decision is logged:

logs/audit_log.json


-  Example workflow:

ticket_received → planning → triage → execution → completed


# Confidence Scoring

Agent assigns:

Priority (High / Medium / Low)

Confidence Score

Low-confidence tickets are automatically escalated.

# Parallel Processing

Multiple tickets processed concurrently using:

asyncio

# Real-Time UI Dashboard

Built using Streamlit:



# Features:

Create tickets
Live processing status
View results
Monitor failures

### Project Structure

hackathon2026-MansiYadav/
│
├── agent/
│   ├── agent.py
│   ├── planner.py
│   ├── executor.py
│   └── memory.py
│
├── tools/
│   ├── customer.py
│   ├── order.py
│   ├── refund.py
│   ├── reply.py
│   ├── escalate.py
│   ├── knowledge_base.py
│   ├── mock_tools.py
│   ├── product.py
│   └── tool_registry.py
│
├── data/
│   └── tickets.json
│   └── queue.json
│
├── logs/
│   ├── audit_log.json
│   └── dead_letter_queue.json
│
├── audit_logger.py
├── dead_letter_queue.py
├── queue_manager.py
├── worker.py
├── ui.py
├── main.py
├── requirements.txt
├── README.md
├── architecture.md
├── failure_modes.md



# Installation

Clone repository:

git clone <https://github.com/mansiyadav1209/hackathon2026-mansi-yadav.git>
cd hackathon2026-mansi-yadav



# Install dependencies:

pip install -r requirements.txt





### Run Project----------------------

# Terminal 1:Start Worker

python worker.py



# Terminal 2:Start UI

streamlit run ui.py
Open Browser
http://localhost:8501

# Example Input

Fill UI with:

- Ticket ID: T1

- Email: user@test.com

- Order ID: O1001

- Message: I want refund

# Example Workflow

Ticket Received
        ↓
Planning
        ↓
Triage
        ↓
Execution
        ↓
Retry (if needed)
        ↓
Escalation (if failed)
        ↓
Completed



# Testing

You can also run batch testing:

python main.py

# Check logs:

logs/audit_log.json



### Hackathon Requirements Covered

Agentic Planning	✅
Tool Execution	✅
Retry Logic	✅
Dead Letter Queue	✅
Audit Logging	✅
Confidence Scoring	✅
Parallel Execution	✅
UI Dashboard	✅
Realistic Architecture	✅



## Architecture Highlights
Planner → Executor architecture
Multi-tool reasoning
Context-aware execution
Self-healing agent
Production-style queue system


# Future Improvements
LLM Planning
Real API integration
Metrics dashboard
Monitoring system
Deployment (Docker / Cloud)

# Author

Mansi Yadav
Agentic AI Hackathon 2026

