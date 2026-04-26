# Travel Planning Multi-Agent System

A production-ready Python project that implements a sophisticated multi-agent travel planning system using **LangGraph**. The system orchestrates 10 specialized agents to provide comprehensive trip planning, including flight bookings, hotel reservations, itinerary building, and user approval workflows.

## 🎯 Features

- **Multi-Agent Architecture**: 10 specialized agents each handling specific aspects of travel planning
- **State-Based Design**: Centralized state management using Pydantic for type safety
- **LangGraph Orchestration**: DAG-based workflow with conditional routing
- **Human-in-the-Loop**: User approval workflow before payment processing
- **Cost Validation**: Guardrail agent ensures total costs stay within budget
- **Family-Friendly**: Special handling for trips with children
- **Production-Ready**: Full logging, type hints, error handling, and secure configuration

## 🏗️ Project Structure

```
travel-agent/
├── agents/                          # Individual agent modules
│   ├── planner.py                  # Analyzes user input
│   ├── budget.py                   # Allocates budget across components
│   ├── flight.py                   # Simulates flight booking
│   ├── hotel.py                    # Finds accommodations
│   ├── places.py                   # Suggests attractions
│   ├── itinerary.py                # Builds day-wise plan
│   ├── guardrail.py                # Validates costs
│   ├── approval.py                 # HITL approval (user confirmation)
│   ├── payment.py                  # Processes payment
│   └── notification.py             # Sends confirmation
├── graph/
│   └── workflow.py                 # LangGraph orchestration
├── models/
│   └── state.py                    # Pydantic state definition
├── services/
│   └── llm.py                      # LLM client initialization
├── utils/
│   ├── config.py                   # Configuration management
│   └── logger.py                   # Logging setup
├── main.py                         # Application entry point
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variable template
├── .gitignore                      # Git ignore rules
└── README.md                       # This file
```

## 🔄 Workflow Overview

```
┌─────────┐
│ Planner │ - Analyzes trip details
└────┬────┘
     │
┌────▼────────┐
│   Budget    │ - Allocates budget (30% flight, 40% hotel, 30% activities)
└────┬────────┘
     │
┌────▼────────┐
│   Flight    │ - Calculates & books flights
└────┬────────┘
     │
┌────▼────────┐
│    Hotel    │ - Finds family-friendly accommodations
└────┬────────┘
     │
┌────▼────────┐
│    Places   │ - Suggests kid-friendly or adult attractions
└────┬────────┘
     │
┌────▼──────────┐
│  Itinerary    │ - Builds day-wise plan
└────┬──────────┘
     │
┌────▼──────────────┐
│   Guardrail       │ - Validates total cost ≤ budget
└────┬──────────────┘
     │
┌────▼──────────┐
│   Approval    │ - User approves/rejects plan (HITL)
└────┬──┬───────┘
     │  │
 YES │  │ NO
     │  └──► END
     │
┌────▼──────────┐
│   Payment     │ - Process payment
└────┬──────────┘
     │
┌────▼──────────────┐
│  Notification     │ - Send confirmation
└────┬──────────────┘
     │
    END
```

## 📋 State Definition

The central `TravelState` Pydantic model includes:

### User Input Fields
- `source`: Starting location
- `destination`: Target destination
- `start_date`: Trip start (YYYY-MM-DD)
- `end_date`: Trip end (YYYY-MM-DD)
- `budget`: Total budget (USD)
- `adults`: Number of adults
- `children`: List of children ages

### Intermediate Fields
- `flight`: Flight booking details
- `hotel`: Hotel reservation details
- `places`: Suggested attractions
- `itinerary`: Day-wise plan
- `total_cost`: Calculated total
- `approved`: User approval status
- `error`: Error messages

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- OpenAI API key

### Installation

1. **Clone the repository** (or extract the project)
   ```bash
   cd travel-agent
   ```

2. **Create a virtual environment**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=sk-...
   # MODEL_NAME=gpt-4-turbo
   ```

5. **Run the application**
   ```bash
   python main.py
   ```

### Quick Start

The `main.py` includes two sample scenarios:

```python
# Family trip to Hawaii (default)
travel_request = get_sample_travel_request()

# Or adult-only trip to Paris
travel_request = get_adult_travel_request()
```

Edit `main.py` to switch between scenarios or add your own.

## 🔧 Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```env
# Required
OPENAI_API_KEY=your_api_key_here
MODEL_NAME=gpt-4-turbo

# Optional
DEBUG_MODE=false
LOG_LEVEL=INFO
```

### Logging

Controls logging level via `LOG_LEVEL`:
- `DEBUG`: Detailed diagnostic information
- `INFO`: General workflow events
- `WARNING`: Important warnings
- `ERROR`: Error messages
- `CRITICAL`: Critical issues

## 👥 Agents Overview

### 1. **Planner Agent**
- Analyzes user input
- Calculates derived fields (duration, travelers count)
- Decides planning steps
- Logs trip characteristics

### 2. **Budget Agent**
- Allocates budget across components
- Default allocation:
  - Flights: 30%
  - Hotel: 40%
  - Activities: 30%

### 3. **Flight Agent**
- Calculates flight prices based on:
  - Number of travelers
  - Route (simulated variation)
  - Date of travel
- Simulates booking with airline selection

### 4. **Hotel Agent**
- Finds family-friendly accommodations (if children present)
- Otherwise, finds general accommodations
- Calculates nightly rates
- Includes amenities based on trip type

### 5. **Places Agent**
- Suggests kid-friendly attractions (if children present)
- Otherwise, suggests adult attractions
- Returns 4-6 diverse recommendations

### 6. **Itinerary Agent**
- Builds comprehensive day-wise plan
- Includes travel days and rest days
- Integrates all suggestions
- Creates cost summary

### 7. **Guardrail Agent**
- Validates total cost ≤ budget
- Checks all bookings are complete
- Ensures data consistency
- Raises errors if validations fail

### 8. **Approval Agent** (HITL)
- Displays complete itinerary
- Shows cost breakdown
- Requests user confirmation
- Stores approval decision

### 9. **Payment Agent**
- Simulates payment processing
- Generates confirmation numbers
- Stores payment status
- Handles payment errors

### 10. **Notification Agent**
- Sends comprehensive confirmation
- Displays booking summary
- Provides next steps
- Logs confirmation details

## 🎨 Customization

### Adding New Agents

1. Create a new agent file in `agents/`:
   ```python
   # agents/custom_agent.py
   from models.state import TravelState
   from utils.logger import get_logger
   
   logger = get_logger(__name__)
   
   def custom_agent(state: TravelState) -> TravelState:
       """Custom agent description."""
       logger.info("Custom agent processing")
       # Your logic here
       return state
   ```

2. Add to `agents/__init__.py`
3. Register in `graph/workflow.py`

### Replacing Mock APIs with Real APIs

Each agent has clear separation between logic and data sources. To integrate real APIs:

1. **Flight Booking**: Replace `flight_agent` logic with actual API calls (e.g., Amadeus, Sabre)
2. **Hotel Booking**: Use real providers (e.g., Booking.com, Hotels.com API)
3. **Attractions**: Use location/tourism APIs (e.g., Google Places, ToursByLocals)
4. **Payment**: Integrate with payment processors (Stripe, PayPal)

### Adding LLM-Powered Features

The system includes LLM service initialization for future enhancement:

```python
from services.llm import get_llm

llm = get_llm()
# Use LLM for:
# - Smart itinerary generation
# - Natural language requests
# - Dynamic recommendations based on user preferences
```

### Adding RAG (Retrieval-Augmented Generation)

Future enhancement structure:

```python
# models/rag.py
# - Document loaders
# - Vector store initialization
# - Retrieval chains

# agents/rag_agent.py
# - Use RAG for enhanced recommendations
```

### Adding MCP (Model Context Protocol)

Future extension points:

```python
# services/mcp.py
# - MCP server initialization
# - Context management
# - Tool definitions

# agents/mcp_agent.py
# - Leverage MCP tools for external data
```

## 🧪 Testing

### Basic Test Run

```bash
# Run with default scenario
python main.py

# When prompted for approval, type "yes" or "no"
```

### Custom Test Request

Edit `main.py` and modify `get_sample_travel_request()`:

```python
def custom_test_request() -> dict:
    return {
        "source": "Los Angeles",
        "destination": "Tokyo",
        "start_date": "2025-06-01",
        "end_date": "2025-06-15",
        "budget": 6000,
        "adults": 2,
        "children": [10],
    }

# In main.py
travel_request = custom_test_request()
```

## 📊 Expected Output

Running the system produces:

1. **Detailed Logs**: Info about each agent's processing
2. **Trip Summary**: Overview of all bookings
3. **Cost Breakdown**: Detailed cost allocation
4. **User Approval**: Interactive prompt for confirmation
5. **Confirmation Message**: Final booking details

Example output snippet:
```
========================================
PLEASE REVIEW YOUR TRAVEL PLAN
========================================
=== TRIP ITINERARY ===
From: New York
To: Honolulu, Hawaii
Duration: 7 days

Day 1 (2025-05-20): Arrival and Hotel check-in
Day 2 (2025-05-21): Visit Water Park
...
========================================
Total Cost: $4,850
Your Budget: $5,000
Remaining Budget: $150
========================================

Do you approve this travel plan? (yes/no): yes
✓ Travel plan approved!
```

## 🔐 Security Considerations

- **API Keys**: Never commit `.env` file; use `.env.example` as template
- **Validation**: All inputs validated using Pydantic
- **Error Handling**: Graceful error messages without exposing internals
- **Logging**: Sensitive data redacted from logs
- **Configuration**: Environment-based for flexibility

## 🚧 Future Enhancements

1. **Database Integration**: Persist bookings and user preferences
2. **RAG System**: Enhanced recommendations using document retrieval
3. **MCP Integration**: Multi-turn conversations with context layer
4. **Real APIs**: Integration with actual booking systems
5. **Payment Gateway**: Stripe or PayPal integration
6. **Notifications**: Email and SMS confirmations
7. **Analytics**: Track usage patterns and preferences
8. **Multi-Language**: Support for international requests
9. **Alternative Agents**: ML-based optimization agents
10. **Async Processing**: Background job queue for long operations

## 📝 Development Guidelines

### Type Hints
All functions include complete type hints:
```python
def agent_function(state: TravelState) -> TravelState:
    pass
```

### Docstrings
Use Google-style docstrings:
```python
def function(param: str) -> int:
    """
    Brief description.
    
    Extended description if needed.
    
    Args:
        param: Parameter description.
    
    Returns:
        Return value description.
    
    Raises:
        ValueError: When conditions are met.
    """
```

### Logging
Use structured logging:
```python
logger = get_logger(__name__)
logger.info("Message")           # General info
logger.debug("Debug info")       # Detailed debugging
logger.warning("Warning")        # Important warnings
logger.error("Error", exc_info=True)  # Errors with traceback
```

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- **Solution**: Copy `.env.example` to `.env` and add your API key

### "Module not found" errors
- **Solution**: Ensure virtual environment is activated and dependencies installed
  ```bash
  pip install -r requirements.txt
  ```

### LangGraph import errors
- **Solution**: Verify LangGraph version compatibility
  ```bash
  pip install --upgrade langgraph
  ```

### State validation errors
- **Solution**: Check state initialization with valid dates (YYYY-MM-DD format)

## 📄 License

This project is provided as-is for educational and commercial use.

## 🤝 Contributing

To extend this project:

1. Follow the modular structure
2. Add comprehensive type hints
3. Include docstrings
4. Use logging appropriately
5. Maintain state immutability in agents
6. Test with diverse inputs

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review agent documentation
3. Examine log output for details
4. Verify environment configuration

---

**Built with ❤️ using LangGraph and LangChain**
