"""
Hotel agent for the travel planning system.

Responsible for finding and booking accommodations.
"""

from models.state import TravelState
from utils.logger import get_logger
import random


logger = get_logger(__name__)


"""
Hotel agent for the travel planning system.

Responsible for finding and booking accommodations.
"""

from models.state import TravelState
from services.llm import get_llm
from utils.logger import get_logger
import random


logger = get_logger(__name__)


def hotel_agent(state: TravelState) -> TravelState:
    """
    Hotel agent - finds and books family-friendly or suitable accommodations using LLM.
    
    Uses LLM to recommend appropriate hotels considering:
    - Number of adults and children
    - Trip duration and budget
    - Kid-friendly amenities if children present
    - Location and ratings
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with hotel booking details.
    """
    if state.hotel is None:
        state.hotel = {}
    
    logger.info(f"Hotel agent: Finding accommodation for {state.trip_duration} nights in {state.destination}")
    
    # Get LLM instance
    llm = get_llm(temperature=0.4)
    
    # Determine hotel requirements
    is_family_trip = len(state.children) > 0
    allocated_budget = state.hotel.get("allocated_budget", state.budget // 3)
    
    family_context = ""
    if is_family_trip:
        family_context = f"Family trip with {len(state.children)} children (ages: {', '.join(map(str, state.children))}). Must be family-friendly with kid amenities."
    else:
        family_context = "Adult trip. Can be boutique, business, or luxury hotel."
    
    prompt = f"""
    Recommend a suitable hotel in {state.destination} for a {state.trip_duration}-night stay.
    
    Requirements:
    - {family_context}
    - Travelers: {state.travelers_count} people ({state.adults} adults, {len(state.children)} children)
    - Dates: {state.start_date} to {state.end_date}
    - Budget: ${allocated_budget} total for accommodation
    - Location: Central or convenient to attractions
    
    Provide details in this format:
    HOTEL_NAME: [Realistic hotel name in destination]
    TYPE: [Hotel/Resort/Boutique/etc.]
    RATING: [4.2/4.8/etc.]
    NIGHTLY_RATE: [120/250/etc.]
    AMENITIES: [Pool, WiFi, Restaurant, Kids Club, Spa, etc.]
    
    Keep NIGHTLY_RATE realistic for the destination and within budget.
    """
    
    try:
        # Get hotel recommendation from LLM
        response = llm.invoke(prompt)
        hotel_data = _parse_hotel_response(response.content)
        
        # Calculate costs
        nightly_rate = hotel_data.get("nightly_rate", 150)
        total_hotel_cost = nightly_rate * state.trip_duration
        
        # Ensure within budget
        if total_hotel_cost > allocated_budget:
            logger.warning(f"LLM hotel cost (${total_hotel_cost}) exceeds budget (${allocated_budget}), adjusting")
            nightly_rate = int(allocated_budget / state.trip_duration)
            total_hotel_cost = nightly_rate * state.trip_duration
        
        # Create hotel details
        state.hotel.update({
            "name": hotel_data.get("name", f"Hotel in {state.destination}"),
            "type": hotel_data.get("type", "Hotel"),
            "check_in": state.start_date,
            "check_out": state.end_date,
            "nights": state.trip_duration,
            "guests": state.travelers_count,
            "nightly_rate": nightly_rate,
            "total_cost": total_hotel_cost,
            "rating": hotel_data.get("rating", 4.5),
            "amenities": hotel_data.get("amenities", _get_fallback_amenities(is_family_trip)),
            "status": "booked"
        })
        
        logger.info(f"Hotel booked: {state.hotel['name']} - {state.trip_duration} nights @ ${nightly_rate}/night")
        if is_family_trip:
            logger.debug(f"Family amenities: {', '.join(state.hotel['amenities'])}")
        
    except Exception as e:
        logger.error(f"LLM hotel recommendation failed: {e}, using fallback")
        state.hotel.update(_create_fallback_hotel(state, is_family_trip))
    
    return state


def _parse_hotel_response(response_text: str) -> dict:
    """
    Parse LLM hotel recommendation response.
    
    Args:
        response_text: Raw LLM response
    
    Returns:
        Dictionary with hotel data
    """
    data = {}
    lines = response_text.split('\n')
    
    for line in lines:
        line = line.strip()
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip().lower().replace(' ', '_')
            value = value.strip()
            
            if key == 'hotel_name':
                data['name'] = value
            elif key == 'type':
                data['type'] = value
            elif key == 'rating':
                try:
                    data['rating'] = float(''.join(c for c in value if c.isdigit() or c == '.'))
                except:
                    data['rating'] = 4.5
            elif key == 'nightly_rate':
                try:
                    data['nightly_rate'] = int(''.join(c for c in value if c.isdigit()))
                except:
                    data['nightly_rate'] = 150
            elif key == 'amenities':
                # Parse comma-separated amenities
                amenities = [a.strip() for a in value.split(',') if a.strip()]
                data['amenities'] = amenities if amenities else _get_fallback_amenities(True)
    
    # Ensure required fields
    if 'name' not in data:
        data['name'] = "Recommended Hotel"
    if 'nightly_rate' not in data:
        data['nightly_rate'] = 150
    if 'amenities' not in data:
        data['amenities'] = _get_fallback_amenities(True)
    
    return data


def _create_fallback_hotel(state: TravelState, is_family_trip: bool) -> dict:
    """
    Create fallback hotel booking when LLM fails.
    
    Args:
        state: Current travel state
        is_family_trip: Whether this is a family trip
    
    Returns:
        Hotel booking dictionary
    """
    allocated_budget = state.hotel.get("allocated_budget", state.budget // 3)
    nightly_rate = int(allocated_budget / state.trip_duration) if state.trip_duration > 0 else 100
    total_hotel_cost = nightly_rate * state.trip_duration
    
    hotel_types = (
        ["Family Resort", "Family Hotel", "Kid-Friendly Accommodation"]
        if is_family_trip
        else ["Boutique Hotel", "Business Hotel", "Resort"]
    )
    
    return {
        "name": f"{random.choice(hotel_types)} in {state.destination}",
        "type": "Hotel",
        "check_in": state.start_date,
        "check_out": state.end_date,
        "nights": state.trip_duration,
        "guests": state.travelers_count,
        "nightly_rate": nightly_rate,
        "total_cost": total_hotel_cost,
        "rating": round(random.uniform(4.0, 5.0), 1),
        "amenities": _get_fallback_amenities(is_family_trip),
        "status": "booked"
    }


def _get_fallback_amenities(is_family_trip: bool) -> list[str]:
    """
    Get fallback hotel amenities based on trip type.
    
    Args:
        is_family_trip: Whether this is a family trip.
    
    Returns:
        List of amenities.
    """
    if is_family_trip:
        return [
            "Pool",
            "Kids Club",
            "Family Suites",
            "Restaurant",
            "Playground",
            "WiFi"
        ]
    else:
        return [
            "Gym",
            "Spa",
            "WiFi",
            "Restaurant",
            "Bar",
            "Business Center"
        ]
