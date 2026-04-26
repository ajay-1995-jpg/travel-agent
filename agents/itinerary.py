"""
Itinerary agent for the travel planning system.

Responsible for building a day-wise travel plan.
"""

from models.state import TravelState
from utils.logger import get_logger
from datetime import datetime, timedelta


logger = get_logger(__name__)


"""
Itinerary agent for the travel planning system.

Responsible for building a day-wise travel plan.
"""

from models.state import TravelState
from services.llm import get_llm
from utils.logger import get_logger
from datetime import datetime, timedelta


logger = get_logger(__name__)


def itinerary_agent(state: TravelState) -> TravelState:
    """
    Itinerary agent - builds a comprehensive day-wise travel plan using LLM.
    
    Creates a detailed itinerary including:
    - Travel days with realistic timing
    - Hotel stays and check-in/out
    - Places to visit with context
    - Daily activities and meals
    - Travel logistics
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with complete itinerary.
    """
    logger.info("Itinerary agent: Building intelligent day-wise travel plan")
    
    if state.trip_duration is None or state.trip_duration <= 0:
        logger.warning("Invalid trip duration, setting to 1 day")
        state.trip_duration = 1
    
    # Get LLM instance
    llm = get_llm(temperature=0.3)  # Lower temperature for structured output
    
    # Build context for LLM
    places_list = ", ".join(state.places) if state.places else "local attractions"
    family_info = ""
    if state.children:
        family_info = f"Family trip with {len(state.children)} children (ages: {', '.join(map(str, state.children))}). Include family-friendly activities and consider children's energy levels."
    else:
        family_info = "Adult trip. Include cultural activities and relaxation time."
    
    planner_context = f"Planner insights: {state.planning_insights}\n" if state.planning_insights else ""

    prompt = f"""
    Create a detailed {state.trip_duration}-day itinerary for a trip from {state.source} to {state.destination}.
    
    {planner_context}TRIP DETAILS:
    - Travelers: {state.travelers_count} people ({state.adults} adults, {len(state.children)} children)
    - Dates: {state.start_date} to {state.end_date}
    - Hotel: {state.hotel.get('name', 'Local hotel')}
    - Suggested Activities: {places_list}
    - Activities Budget: ${int(state.budget * 0.30)}
    - Context: {family_info}
    
    REQUIREMENTS:
    - Day 1: Always include arrival and hotel check-in
    - Last Day: Always include hotel checkout and departure
    - Include realistic timing (travel time, meal times, rest periods)
    - Balance activities with relaxation
    - Consider weather and energy levels
    - Include meals and transportation mentions
    - Keep activities varied and engaging
    
    FORMAT:
    === TRIP ITINERARY ===
    From: {state.source}
    To: {state.destination}
    Duration: {state.trip_duration} days
    
    Day 1 (YYYY-MM-DD): [Detailed morning activity]
    [Afternoon activity with timing]
    [Evening activity and dinner]
    
    Day 2 (YYYY-MM-DD): [Continue pattern]
    ...
    
    === COST SUMMARY ===
    Flight: ${state.flight.get('total_cost', 0) if state.flight else 0}
    Hotel: ${state.hotel.get('total_cost', 0) if state.hotel else 0}
    Budget for Activities: ${int(state.budget * 0.30)}
    """
    
    try:
        # Call LLM
        response = llm.invoke(prompt)
        state.itinerary = response.content
        
        logger.info(f"LLM generated detailed {state.trip_duration}-day itinerary")
        
    except Exception as e:
        logger.error(f"LLM call failed for itinerary: {e}, using fallback")
        state.itinerary = _create_fallback_itinerary(state)
    
    return state


def _create_fallback_itinerary(state: TravelState) -> str:
    """
    Create a basic fallback itinerary when LLM is unavailable.
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Basic itinerary string.
    """
    logger.info("Creating fallback itinerary")
    
    itinerary_lines = []
    itinerary_lines.append("=== TRIP ITINERARY ===")
    itinerary_lines.append(f"From: {state.source}")
    itinerary_lines.append(f"To: {state.destination}")
    itinerary_lines.append(f"Duration: {state.trip_duration} days")
    itinerary_lines.append("")
    
    # Add day-by-day plan
    try:
        start_date = datetime.strptime(state.start_date, "%Y-%m-%d")
    except ValueError:
        logger.error("Invalid start date format")
        start_date = datetime.now()
    
    places = state.places or ["Local attractions"]
    place_index = 0
    
    for day in range(1, state.trip_duration + 1):
        current_date = start_date + timedelta(days=day - 1)
        date_str = current_date.strftime("%Y-%m-%d")
        
        if day == 1:
            activity = "Arrival and Hotel check-in"
        elif day == state.trip_duration:
            activity = "Hotel checkout and Departure"
        else:
            activity = f"Visit {places[place_index % len(places)]}"
            place_index += 1
        
        itinerary_lines.append(f"Day {day} ({date_str}): {activity}")
    
    itinerary_lines.append("")
    itinerary_lines.append("=== COST SUMMARY ===")
    itinerary_lines.append(f"Flight: ${state.flight.get('total_cost', 0) if state.flight else 0}")
    itinerary_lines.append(f"Hotel: ${state.hotel.get('total_cost', 0) if state.hotel else 0}")
    itinerary_lines.append(f"Budget for Activities: ${int(state.budget * 0.30)}")
    
    return "\n".join(itinerary_lines)
