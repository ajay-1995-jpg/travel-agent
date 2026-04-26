"""
QUICKSTART.md - Get started in 5 minutes
==========================================
"""

# ⚡ Quick Start Guide

## 30-Second Setup

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Setup environment
cp .env.example .env
# Edit .env - Add your OPENAI_API_KEY

# 4. Run!
python main.py
```

## First Run Walkthrough

1. **Setup** (see above)

2. **Run the system**:
   ```bash
   python main.py
   ```

3. **Watch the workflow**:
   - Planner analyzes your trip (New York → Hawaii, family of 3)
   - Budget allocates $5000
   - Flight booked: ~$1500
   - Hotel booked: ~$2000
   - Attractions suggested
   - Itinerary built
   - Costs validated
   - **User approval requested** ← **YOU ARE HERE**

4. **Approve the plan**:
   ```
   Do you approve this travel plan? (yes/no): yes
   ```

5. **Payment processed** ✓
   - Confirmation number generated
   - Status: Completed

6. **Confirmation sent** ✓
   - Displays booking summary
   - Next steps provided

## What Just Happened?

```
Initial Request
        ↓
[Planner] → Analyzes trip details
        ↓
[Budget] → Splits budget
        ↓
[Flight] → Books flights
        ↓
[Hotel] → Books hotel
        ↓
[Places] → Suggests attractions
        ↓
[Itinerary] → Creates day-plan
        ↓
[Guardrail] → Validates costs
        ↓
[Approval] → 👤 YOU APPROVE
        ↓
[Payment] → Processes payment
        ↓
[Notification] → Sends confirmation
        ↓
Complete ✓
```

## Troubleshooting

### API Key Error
```
ValueError: OPENAI_API_KEY not found
```
**Fix**: Edit `.env` and add your OpenAI API key

### Module Not Found
```
ModuleNotFoundError: No module named 'langgraph'
```
**Fix**: 
```bash
pip install -r requirements.txt
```

### Date Format Error
**Fix**: Ensure dates are YYYY-MM-DD format in requests

## Try Different Scenarios

Edit `main.py` line ~140:

```python
# Current: Family trip to Hawaii
travel_request = get_sample_travel_request()

# Or try: Adult-only trip to Paris
travel_request = get_adult_travel_request()
```

Or create custom:
```python
travel_request = {
    "source": "Boston",
    "destination": "Tokyo",
    "start_date": "2025-07-01",
    "end_date": "2025-07-14",
    "budget": 8000,
    "adults": 1,
    "children": [],
}
```

## Next Steps

1. **Understand the architecture**: Read [README.md](README.md)
2. **Explore agents**: Check `agents/` folder
3. **Customize**: Modify agents or add new ones
4. **Extend**: Add real APIs, database, etc.
5. **Deploy**: Set up for production use

## Key Files to Know

| File | Purpose |
|------|---------|
| `main.py` | Entry point - run this |
| `.env` | Configuration (create from `.env.example`) |
| `models/state.py` | Data structure for trips |
| `agents/` | Where agents live (10 modules) |
| `graph/workflow.py` | How agents connect |
| `README.md` | Full documentation |

## Common Customizations

### Change Budget Allocation
Edit `agents/budget.py`:
```python
flight_budget = int(state.budget * 0.40)  # 40% flights
hotel_budget = int(state.budget * 0.35)   # 35% hotel
```

### Add New Attraction Category
Edit `agents/places.py`:
```python
all_places = [
    "Water Park",
    "YOUR_NEW_PLACE",  # Add here
    "Zoo",
]
```

### Modify Approval Flow
Edit `main.py` - Change sample trip before running, or edit the approval prompt in `agents/approval.py`

## Environment Variables Reference

```env
# Required
OPENAI_API_KEY=sk-...

# Optional (defaults shown)
MODEL_NAME=gpt-4-turbo
LOG_LEVEL=INFO
DEBUG_MODE=false
```

## Performance Notes

- First run: ~10-15 seconds (LLM initialization)
- Subsequent runs: ~5-8 seconds
- Most time spent in LLM calls
- All mock APIs return instantly

## Getting Help

1. Check error message carefully
2. Review [README.md](README.md) troubleshooting
3. Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for detailed info
4. Enable DEBUG logging:
   ```
   LOG_LEVEL=DEBUG
   python main.py
   ```

## Ready to Build?

Now that you know the basics:

- **Add a real flight API**: Replace `flight_agent` logic
- **Connect to database**: Store bookings in DB
- **Build a web interface**: Wrap with FastAPI/Flask
- **Add email notifications**: Send confirmation emails
- **Enable async processing**: Use task queues

See [README.md](README.md) for full extensibility guide.

---

**That's it! You now understand the travel planning system.** 🎉
