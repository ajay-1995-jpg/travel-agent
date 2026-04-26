"""
Planner agent for the travel planning system.

Responsible for understanding user requirements and planning the trip steps.
"""

from models.state import TravelState
from services.llm import get_llm
from utils.logger import get_logger


logger = get_logger(__name__)


"""
Planner agent for the travel planning system.

Responsible for understanding user requirements and planning the trip steps.
"""

from models.state import TravelState
from services.llm import get_llm
from utils.logger import get_logger


logger = get_logger(__name__)


def planner_agent(state: TravelState) -> TravelState:
    """
    Planner agent - analyzes user input and decides planning steps using LLM.
    
    Uses LLM to analyze the trip requirements and provide intelligent insights:
    - Validates trip feasibility
    - Assesses budget appropriateness
    - Considers seasonal factors
    - Provides planning recommendations
    
    Args:
        state: Current travel planning state.
    
    Returns:
        Updated state with extracted information and LLM insights.
    """
    logger.info(f"Planner agent: Analyzing trip from {state.source} to {state.destination}")
    
    # Calculate derived fields
    state.travelers_count = state.calculate_travelers()
    state.trip_duration = state.calculate_duration()
    
    logger.info(f"Trip duration: {state.trip_duration} days, Total travelers: {state.travelers_count}")
    logger.debug(f"Adults: {state.adults}, Children: {state.children}, Budget: ${state.budget}")
    
    # Get LLM for intelligent trip analysis
    llm = get_llm(temperature=0.3)
    
    # Build analysis prompt
    family_info = ""
    if state.children:
        family_info = f"Family trip with {len(state.children)} children (ages: {', '.join(map(str, state.children))})."
    
    prompt = f"""
    Analyze this travel request and provide planning insights:
    
    TRIP DETAILS:
    - From: {state.source}
    - To: {state.destination}
    - Dates: {state.start_date} to {state.end_date} ({state.trip_duration} days)
    - Travelers: {state.travelers_count} ({state.adults} adults, {len(state.children)} children)
    - Budget: ${state.budget}
    - Context: {family_info}
    
    ANALYSIS REQUEST:
    1. Is this budget realistic for the destination and duration?
    2. Any seasonal considerations or weather factors?
    3. Family-friendly considerations if applicable?
    4. Recommended budget allocation percentages?
    
    Return a brief analysis (3-4 sentences) with key insights.
    """
    
    try:
        # Get planning insights from LLM
        response = llm.invoke(prompt)
        planning_insights = response.content.strip()
        
        logger.info("LLM Trip Analysis:")
        for line in planning_insights.split('\n')[:3]:  # Log first 3 lines
            if line.strip():
                logger.info(f"  {line.strip()}")
        
        # Store insights in state for potential use by other agents
        state.planning_insights = planning_insights
        
    except Exception as e:
        logger.error(f"LLM planning analysis failed: {e}, proceeding with basic planning")
    
    # Log planning decisions
    planning_notes = []
    if state.children:
        planning_notes.append(f"Family trip with {len(state.children)} children")
    if state.budget < 2000:
        planning_notes.append("Budget-conscious trip")
    elif state.budget > 5000:
        planning_notes.append("Premium experience possible")
    else:
        planning_notes.append("Standard comfort level")
    
    logger.info(f"Planning notes: {', '.join(planning_notes)}")
    
    return state
