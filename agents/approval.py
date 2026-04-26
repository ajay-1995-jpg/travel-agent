"""
Approval agent for the travel planning system.

Responsible for human-in-the-loop approval of the travel plan.
"""

from models.state import TravelState
from utils.logger import get_logger


logger = get_logger(__name__)


def approval_agent(state: TravelState) -> TravelState:
    """
    Approval agent - requests user approval for the travel plan (HITL).
    
    Displays the complete itinerary and asks for user confirmation.
    User can approve (yes) or reject (no) the plan.
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with approval status.
    """
    logger.info("Approval agent: Requesting user approval")
    
    # Display itinerary
    print("\n" + "=" * 60)
    print("PLEASE REVIEW YOUR TRAVEL PLAN")
    print("=" * 60)
    print(state.itinerary)
    print("=" * 60)
    print(f"\nTotal Cost: ${state.total_cost}")
    print(f"Your Budget: ${state.budget}")
    print(f"Remaining Budget: ${state.budget - state.total_cost}")
    print("=" * 60 + "\n")
    
    # Request approval
    max_attempts = 3
    for attempt in range(max_attempts):
        user_input = input("Do you approve this travel plan? (yes/no): ").strip().lower()
        
        if user_input in ["yes", "y"]:
            state.approved = True
            logger.info("User approved the travel plan")
            print("✓ Travel plan approved!")
            return state
        elif user_input in ["no", "n"]:
            state.approved = False
            logger.info("User rejected the travel plan")
            print("✗ Travel plan rejected. Returning for modifications...")
            return state
        else:
            remaining = max_attempts - attempt - 1
            if remaining > 0:
                print(f"Invalid input. Please enter 'yes' or 'no'. ({remaining} attempts remaining)")
            else:
                logger.warning("Max approval attempts exceeded, defaulting to rejection")
                state.approved = False
                return state
    
    return state
