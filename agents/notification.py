"""
Notification agent for the travel planning system.

Responsible for sending confirmation messages.
"""

from models.state import TravelState
from utils.logger import get_logger
from datetime import datetime


logger = get_logger(__name__)


def notification_agent(state: TravelState) -> TravelState:
    """
    Notification agent - sends confirmation notification to user.
    
    Displays:
    - Booking confirmation
    - Trip summary
    - Important details
    - Next steps
    
    Args:
        state: Current travel planning state with completed bookings.
    
    Returns:
        Updated state (unchanged).
    """
    logger.info("Notification agent: Sending confirmation notification")
    
    # Display confirmation
    confirmation_message = f"""
{'=' * 70}
                    ✓ BOOKING CONFIRMED!
{'=' * 70}

Dear Traveler,

Your travel plan has been successfully booked and confirmed!

TRIP SUMMARY
{'─' * 70}
From: {state.source} → To: {state.destination}
Travel Dates: {state.start_date} to {state.end_date}
Duration: {state.trip_duration} days
Total Travelers: {state.travelers_count} ({state.adults} adults, {len(state.children)} children)

FLIGHT DETAILS
{'─' * 70}
Airline: {state.flight.get('airline', 'N/A')}
Route: {state.flight.get('route', 'N/A')}
Departure: {state.start_date}
Total Cost: ${state.flight.get('total_cost', 0)}
Confirmation: {state.flight.get('confirmation', 'N/A')}

ACCOMMODATION
{'─' * 70}
Hotel: {state.hotel.get('name', 'N/A')}
Check-in: {state.hotel.get('check_in', 'N/A')}
Check-out: {state.hotel.get('check_out', 'N/A')}
Total Cost: ${state.hotel.get('total_cost', 0)}
Confirmation: {state.hotel.get('confirmation', 'N/A')}

COST BREAKDOWN
{'─' * 70}
Flights: ${state.flight.get('total_cost', 0)}
Hotel: ${state.hotel.get('total_cost', 0)}
Activities & Food Budget: ${int(state.budget * 0.30)}
{'─' * 70}
TOTAL: ${state.total_cost}

NEXT STEPS
{'─' * 70}
1. Check your email for detailed itinerary and booking confirmations
2. Ensure all travelers have valid passports/documents
3. Download mobile boarding passes 24 hours before departure
4. Contact us for any modifications

Booking Reference: TRIP{state.total_cost}

Thank you for choosing our travel planning service!
Enjoy your trip!

{'=' * 70}
"""
    
    print(confirmation_message)
    logger.info("Confirmation notification sent successfully")
    logger.info(f"Booking reference: TRIP{state.total_cost}")
    
    return state
