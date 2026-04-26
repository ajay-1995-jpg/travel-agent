"""
Flight agent for the travel planning system.

Responsible for calculating and selecting flight options.
"""

from models.state import TravelState
from utils.logger import get_logger
import random


logger = get_logger(__name__)


"""
Flight agent for the travel planning system.

Responsible for calculating and selecting flight options.
"""

from models.state import TravelState
from services.llm import get_llm
from utils.logger import get_logger
import random


logger = get_logger(__name__)


def flight_agent(state: TravelState) -> TravelState:
    """
    Flight agent - calculates flight costs and books flights using LLM insights.
    
    Uses LLM to get realistic pricing estimates based on:
    - Route and distance
    - Number of travelers
    - Travel dates and season
    - Current market conditions
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with flight booking details.
    """
    if state.flight is None:
        state.flight = {}
    
    logger.info(f"Flight agent: Getting flight pricing insights for {state.source} → {state.destination}")
    
    # Get LLM instance for pricing insights
    llm = get_llm(temperature=0.2)  # Low temperature for consistent pricing
    
    prompt = f"""
    Estimate realistic round-trip flight prices for {state.travelers_count} travelers from {state.source} to {state.destination}.
    
    Travel Details:
    - Departure: {state.start_date}
    - Return: {state.end_date}
    - Travelers: {state.travelers_count} ({state.adults} adults, {len(state.children)} children)
    - Trip Duration: {state.trip_duration} days
    
    Consider:
    - Current season and demand
    - Distance between cities
    - Typical airline pricing
    - Fuel costs and fees
    
    Return ONLY a JSON-like structure:
    {{
        "estimated_total": 1200,
        "per_person": 400,
        "price_range": [800, 1600],
        "confidence": "high"
    }}
    """
    
    try:
        # Get pricing insights from LLM
        response = llm.invoke(prompt)
        pricing_data = _parse_pricing_response(response.content)
        
        # Use LLM-informed pricing with some randomization
        base_price = pricing_data.get("estimated_total", 800)
        price_variation = random.uniform(0.9, 1.1)  # ±10% variation
        total_flight_cost = int(base_price * price_variation)
        
        logger.info(f"LLM estimated base price: ${base_price}, using adjusted price: ${total_flight_cost}")
        
    except Exception as e:
        logger.error(f"LLM pricing failed: {e}, using fallback pricing")
        # Fallback pricing
        base_price = 300
        per_person_cost = 150
        destination_multiplier = random.uniform(0.8, 1.5)
        total_flight_cost = int((base_price + (per_person_cost * state.travelers_count)) * destination_multiplier)
    
    # Respect allocated budget
    allocated_budget = state.flight.get("allocated_budget", state.budget // 3)
    if total_flight_cost > allocated_budget:
        logger.warning(f"LLM flight cost (${total_flight_cost}) exceeds allocated budget (${allocated_budget}), capping cost")
        total_flight_cost = allocated_budget
    
    # Create flight details
    state.flight.update({
        "route": f"{state.source} → {state.destination}",
        "date": state.start_date,
        "return_date": state.end_date,
        "travelers": state.travelers_count,
        "total_cost": total_flight_cost,
        "per_person_cost": total_flight_cost // state.travelers_count,
        "airline": random.choice(["United Airlines", "Delta", "American Airlines", "Southwest"]),
        "status": "booked"
    })
    
    logger.info(f"Flight booked: {state.flight['airline']} - Total cost: ${state.flight['total_cost']}")
    
    return state


def _parse_pricing_response(response_text: str) -> dict:
    """
    Parse LLM pricing response into structured data.
    
    Args:
        response_text: Raw LLM response
    
    Returns:
        Dictionary with pricing data
    """
    try:
        # Simple JSON-like parsing (in production, use proper JSON parsing)
        import json
        # Clean up the response to extract JSON
        cleaned = response_text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        
        pricing_data = json.loads(cleaned.strip())
        return pricing_data
    except:
        # Fallback parsing
        lines = response_text.split('\n')
        estimated_total = 800  # default
        
        for line in lines:
            if '"estimated_total"' in line or 'estimated_total' in line:
                try:
                    # Extract number after colon
                    parts = line.split(':')
                    if len(parts) > 1:
                        num_str = ''.join(c for c in parts[1] if c.isdigit())
                        if num_str:
                            estimated_total = int(num_str)
                except:
                    pass
        
        return {
            "estimated_total": estimated_total,
            "per_person": estimated_total // 2,  # rough estimate
            "price_range": [estimated_total * 0.7, estimated_total * 1.3],
            "confidence": "medium"
        }
