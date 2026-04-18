# import streamlit as st
# import asyncio
# import json
# import os
# from agent.agent import SupportAgent

# st.set_page_config(
#     page_title="AI Support Agent",
#     layout="wide"
# )

# st.title("🤖 AI Support Agent Dashboard")

# # Sidebar
# st.sidebar.header("Controls")

# run_button = st.sidebar.button("Run Agent")

# # Ticket Input
# st.header("📩 Create Ticket")

# ticket_id = st.text_input("Ticket ID", "T100")
# email = st.text_input("Email", "user@test.com")
# order_id = st.text_input("Order ID", "O1001")
# message = st.text_area("Message", "I want refund")


# async def run_agent(ticket):
#     agent = SupportAgent()
#     await agent.handle_ticket(ticket)


# if run_button:

#     ticket = {
#         "ticket_id": ticket_id,
#         "email": email,
#         "order_id": order_id,
#         "message": message
#     }

#     st.info("Running Agent...")

#     asyncio.run(run_agent(ticket))

#     st.success("Processing Complete!")


# # Show Audit Logs
# st.header("📊 Audit Logs")

# if os.path.exists("logs/audit_log.json"):
#     with open("logs/audit_log.json", "r") as f:
#         logs = json.load(f)

#     st.json(logs)

# else:
#     st.warning("No audit logs found")


# # Dead Letter Queue
# st.header("⚠️ Dead Letter Queue")

# if os.path.exists("logs/dead_letter_queue.json"):
#     with open("logs/dead_letter_queue.json", "r") as f:
#         dlq = json.load(f)

#     st.json(dlq)

# else:
#     st.success("No failures yet 🎉")

# import streamlit as st
# import json
# import os
# from queue_manager import queue

# st.set_page_config(layout="wide")

# st.title("🤖 AI Support Agent Control Panel")

# # Ticket Creator
# st.header("Create Ticket")

# ticket_id = st.text_input("Ticket ID")
# email = st.text_input("Email")
# order_id = st.text_input("Order ID")
# message = st.text_area("Message")

# if st.button("Add to Queue"):

#     ticket = {
#         "ticket_id": ticket_id,
#         "email": email,
#         "order_id": order_id,
#         "message": message
#     }

#     queue.add(ticket)

#     st.success("Ticket Added to Queue")


# # Queue View
# st.header("Ticket Queue")

# tickets = queue.get_all()
# st.json(tickets)


# # Audit Logs
# st.header("Audit Logs")

# if os.path.exists("logs/audit_log.json"):

#     with open("logs/audit_log.json") as f:
#         logs = json.load(f)

#     st.json(logs)


# # Dead Letter Queue
# st.header("Dead Letter Queue")

# if os.path.exists("logs/dead_letter_queue.json"):

#     with open("logs/dead_letter_queue.json") as f:
#         dlq = json.load(f)

#     st.json(dlq)
# import streamlit as st
# import json
# import os
# from queue_manager import queue
# import time
# st.experimental_rerun
# st.header("📋 Ticket Status")

# tickets = queue.get_all()

# for ticket in tickets:

#     status = ticket["status"]

#     if status == "queued":
#         st.info(f"{ticket['ticket_id']} - Queued")

#     elif status == "processing":
#         st.warning(f"{ticket['ticket_id']} - Processing")

#     elif status == "completed":
#         st.success(f"{ticket['ticket_id']} - Completed")

#     elif status == "failed":
#         st.error(f"{ticket['ticket_id']} - Failed")



# time.sleep(2)
# st.experimental_rerun()


import streamlit as st
import json
import os
import time
from queue_manager import queue

st.set_page_config(
    page_title="AI Support Agent",
    layout="wide"
)

st.title("🤖 AI Support Agent Control Panel")

# -----------------------------
# Ticket Creation
# -----------------------------

st.header("📩 Create Ticket")

ticket_id = st.text_input("Ticket ID")
email = st.text_input("Email")
order_id = st.text_input("Order ID")
message = st.text_area("Message")

if st.button("Add Ticket"):

    ticket = {
        "ticket_id": ticket_id,
        "email": email,
        "order_id": order_id,
        "message": message
    }

    queue.add(ticket)

    st.success("Ticket added to queue")


# -----------------------------
# Live Ticket Status
# -----------------------------

st.header("📋 Ticket Status")

tickets = queue.get_all()

if tickets:

    for ticket in tickets:

        status = ticket.get("status", "queued")

        if status == "queued":
            st.info(f"{ticket['ticket_id']} - Queued")

        elif status == "processing":
            st.warning(f"{ticket['ticket_id']} - Processing")

        elif status == "completed":
            st.success(f"{ticket['ticket_id']} - Completed")

        elif status == "failed":
            st.error(f"{ticket['ticket_id']} - Failed")

else:
    st.write("No tickets yet")


# -----------------------------
# Audit Logs
# -----------------------------

st.header("📊 Audit Logs")

if os.path.exists("logs/audit_log.json"):

    with open("logs/audit_log.json", "r") as f:
        logs = json.load(f)

    st.json(logs)


# -----------------------------
# Dead Letter Queue
# -----------------------------

st.header("⚠️ Dead Letter Queue")

if os.path.exists("logs/dead_letter_queue.json"):

    with open("logs/dead_letter_queue.json", "r") as f:
        dlq = json.load(f)

    st.json(dlq)


# -----------------------------
# Auto Refresh
# -----------------------------

time.sleep(2)
st.rerun()