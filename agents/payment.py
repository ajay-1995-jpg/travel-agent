"""
Payment agent for the travel planning system.

Responsible for processing payments.
"""

from models.state import TravelState
from utils.logger import get_logger
import random


logger = get_logger(__name__)


def payment_agent(state: TravelState) -> TravelState:
    """
    Payment agent - processes payment for the travel plan.
    
    Simulates payment processing:
    - Validates payment method
    - Processes transaction
    - Generates confirmation
    
    Args:
        state: Current travel planning state with approved=True.
    
    Returns:
        Updated state with payment confirmation.
    """
    logger.info(f"Payment agent: Processing payment of ${state.total_cost}")
    
    # Simulate payment processing
    print(f"\nProcessing payment of ${state.total_cost}...")
    
    # Simulate success (in real scenario, would integrate with payment gateway)
    payment_success = random.choice([True, True, True, True, True])  # 100% success for now
    
    if payment_success:
        confirmation_number = f"TRIP{random.randint(100000, 999999)}"
        logger.info(f"Payment successful. Confirmation: {confirmation_number}")
        
        if state.flight is None:
            state.flight = {}
        if state.hotel is None:
            state.hotel = {}
        
        state.flight["payment_status"] = "completed"
        state.flight["confirmation"] = confirmation_number
        state.hotel["payment_status"] = "completed"
        state.hotel["confirmation"] = confirmation_number
    else:
        logger.error("Payment failed")
        state.error = "Payment processing failed"
        raise RuntimeError("Payment failed")
    
    return state
