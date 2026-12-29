# Multi-Agent Seat Booking System Using an Ontology

A university practical project where software agents request, book and cancel seats. Seat availability is stored in an ontology file (`booking.owl`).

## Aim
To build a multi-agent system that books seats using data from an ontology, and to add a feature for cancelling bookings.

## New Feature: Cancellation Agent
The lecture-built system could book a seat but could not release it. The Cancellation Agent solves this.

- Checks whether the selected seat is booked
- Makes a booked seat available again
- Shows a message if there is no booking to cancel

## Agents

| Agent | Job |
|---|---|
| Booking Request Agent | Asks for a seat |
| Booking Agent | Checks availability and books the seat |
| Cancellation Agent (new) | Cancels a booking |

## Tools Used

| Tool | Purpose |
|---|---|
| Python | Programming language |
| Mesa | Creates and runs the agents |
| RDFLib | Reads and updates the ontology |
| Streamlit | Web interface |

## How It Works
Select seat → click button → agent checks the ontology graph → availability updated → status and log shown

## Files

| File | Description |
|---|---|
| `04_Agent_Ontology.ipynb` | Main code |
| `app.py` | Runs the notebook as a Streamlit app |
| `booking.owl` | Seat data |
| `requirements.txt` | Libraries needed |

## How to Run
1. Download or clone this repository.
2. Open Anaconda Prompt and go to the project folder.
3. Install the libraries:

```
pip install -r requirements.txt
```

4. Start the app:

```
streamlit run app.py
```

5. Open `http://localhost:8501` in your browser.

## How to Use

| Button | What it does |
|---|---|
| Book seat | Books the selected seat |
| Cancel booking | Cancels the booking for the selected seat |
| Run agents | Lets the request agents ask for seats |
| Reset | Reloads seat data from the file |

##
