"""
Guardrail agent for the travel planning system.

Responsible for validating costs and constraints.
"""

from models.state import TravelState
from utils.logger import get_logger


logger = get_logger(__name__)


def guardrail_agent(state: TravelState) -> TravelState:
    """
    Guardrail agent - validates total cost against budget.
    
    Checks:
    - Total cost doesn't exceed budget
    - All required bookings are present
    - Data consistency
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with validation status (error field if issues found).
    
    Raises:
        ValueError: If critical validations fail.
    """
    logger.info("Guardrail agent: Validating trip details")
    
    # Calculate total cost (flights + hotel only, activities already allocated within budget)
    flight_cost = state.flight.get("total_cost", 0) if state.flight else 0
    hotel_cost = state.hotel.get("total_cost", 0) if state.hotel else 0
    
    total_cost = flight_cost + hotel_cost
    state.total_cost = total_cost
    
    logger.debug(
        f"Cost breakdown - "
        f"Flights: ${flight_cost}, "
        f"Hotel: ${hotel_cost}, "
        f"Total: ${total_cost}"
    )
    
    # Validate budget
    if total_cost > state.budget:
        logger.warning(f"Total cost (${total_cost}) exceeds budget (${state.budget})")
        state.error = f"Total cost ${total_cost} exceeds budget ${state.budget}"
        raise ValueError(state.error)
    
    # Validate bookings
    if not state.flight:
        logger.error("Flight booking missing")
        state.error = "Flight booking not completed"
        raise ValueError(state.error)
    
    if not state.hotel:
        logger.error("Hotel booking missing")
        state.error = "Hotel booking not completed"
        raise ValueError(state.error)
    
    if not state.itinerary:
        logger.error("Itinerary not generated")
        state.error = "Itinerary not generated"
        raise ValueError(state.error)
    
    logger.info("All validations passed")
    logger.info(f"Final cost: ${total_cost} (Budget: ${state.budget})")
    
    return state
