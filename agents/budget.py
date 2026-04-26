"""
Budget agent for the travel planning system.

Responsible for allocating budget across flight, hotel, and activities.
"""

from models.state import TravelState
from utils.logger import get_logger


logger = get_logger(__name__)


def budget_agent(state: TravelState) -> TravelState:
    """
    Budget agent - allocates budget across trip components.
    
    Uses a standard allocation:
    - Flights: 30% of budget
    - Hotel: 40% of budget
    - Activities & Food: 30% of budget
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with budget allocations (stored in state for reference).
    """
    logger.info(f"Budget agent: Allocating budget of ${state.budget}")
    
    # Allocate budget percentages
    flight_budget = int(state.budget * 0.30)
    hotel_budget = int(state.budget * 0.40)
    activities_budget = int(state.budget * 0.30)
    
    logger.debug(
        f"Budget allocation - "
        f"Flights: ${flight_budget}, "
        f"Hotel: ${hotel_budget}, "
        f"Activities: ${activities_budget}"
    )
    
    # Store allocation in state for reference (can be used by downstream agents)
    if state.flight is None:
        state.flight = {}
    state.flight["allocated_budget"] = flight_budget
    
    if state.hotel is None:
        state.hotel = {}
    state.hotel["allocated_budget"] = hotel_budget
    
    logger.info("Budget allocation complete")
    
    return state
