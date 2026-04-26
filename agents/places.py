"""
Places agent for the travel planning system.

Responsible for suggesting attractions and places to visit.
"""

from models.state import TravelState
from utils.logger import get_logger
import random


logger = get_logger(__name__)


"""
Places agent for the travel planning system.

Responsible for suggesting attractions and places to visit.
"""

from models.state import TravelState
from services.llm import get_llm
from utils.logger import get_logger


logger = get_logger(__name__)


def places_agent(state: TravelState) -> TravelState:
    """
    Places agent - suggests attractions and places to visit using LLM.
    
    Uses LLM to recommend kid-friendly activities if children are present,
    otherwise suggests popular attractions for adults based on destination.
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with suggested places.
    """
    logger.info(f"Places agent: Getting smart recommendations for {state.destination}")
    
    is_family_trip = len(state.children) > 0
    
    # Get LLM instance
    llm = get_llm(temperature=0.7)
    
    # Build context-aware prompt
    family_context = ""
    if is_family_trip:
        family_context = f"Family trip with {len(state.children)} children (ages: {', '.join(map(str, state.children))}). Focus on kid-friendly activities."
    else:
        family_context = "Adult trip. Focus on cultural, adventure, and relaxation activities."
    
    planner_context = f"Planner insights: {state.planning_insights}\n" if state.planning_insights else ""

    prompt = f"""
    Suggest 6 unique and exciting attractions/activities in {state.destination} for a {state.trip_duration}-day trip.
    
    {planner_context}Context: {family_context}
    Travelers: {state.travelers_count} people ({state.adults} adults, {len(state.children)} children)
    Budget consideration: Activities budget is ${int(state.budget * 0.30)}
    
    Requirements:
    - Mix of indoor and outdoor activities
    - Include some free/low-cost options
    - Consider weather and season (trip dates: {state.start_date} to {state.end_date})
    - Focus on popular, well-reviewed attractions
    
    Return ONLY a numbered list (1-6), one activity per line.
    Keep each suggestion to 2-4 words maximum.
    Example format:
    1. Central Park
    2. Museum of Modern Art
    3. Times Square
    """
    
    try:
        # Call LLM
        response = llm.invoke(prompt)
        recommendations = response.content.strip().split('\n')
        
        # Parse and clean recommendations
        places = []
        for rec in recommendations:
            if rec.strip():
                # Remove numbering and clean up
                clean_place = rec.strip().lstrip('0123456789.-) ')
                if clean_place:
                    places.append(clean_place)
        
        # Ensure we have at least 4 places
        if len(places) < 4:
            logger.warning(f"LLM returned only {len(places)} places, using fallback")
            places = _get_fallback_places(state.destination, is_family_trip)
        
        state.places = places[:6]  # Limit to 6
        
        logger.info(f"LLM recommended {len(state.places)} places: {', '.join(state.places[:3])}...")
        
    except Exception as e:
        logger.error(f"LLM call failed for places: {e}, using fallback")
        state.places = _get_fallback_places(state.destination, is_family_trip)
    
    return state


def _get_fallback_places(destination: str, is_family_trip: bool) -> list[str]:
    """
    Fallback places when LLM is unavailable.
    
    Args:
        destination: Travel destination
        is_family_trip: Whether this is a family trip
    
    Returns:
        List of fallback places
    """
    if is_family_trip:
        return [
            "Water Park",
            "Zoo & Animal Sanctuary", 
            "Children's Museum",
            "Beach/Lake",
            "Adventure Park",
            "Interactive Aquarium"
        ]
    else:
        return [
            "Historic Downtown",
            "Art Museums",
            "Local Markets",
            "Scenic Viewpoints",
            "Cultural Heritage Sites",
            "Fine Dining Restaurants"
        ]
