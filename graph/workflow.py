"""
Graph workflow for the travel planning system.

Uses LangGraph to orchestrate agents in a directed acyclic graph (DAG)
with conditional routing for approval flows.
"""

from typing import Literal
from langgraph.graph import StateGraph, END
from models.state import TravelState
from agents import (
    planner_agent,
    budget_agent,
    flight_agent,
    hotel_agent,
    places_agent,
    itinerary_agent,
    guardrail_agent,
    approval_agent,
    payment_agent,
    notification_agent,
)
from utils.logger import get_logger


logger = get_logger(__name__)


def create_travel_graph() -> StateGraph:
    """
    Create the travel planning workflow graph.
    
    The graph orchestrates the following flow:
    
    planner → budget → flight → hotel → places → itinerary → 
    guardrail → approval → [conditional] → payment → notification
    
    Args:
        None
    
    Returns:
        Compiled StateGraph for the travel planning workflow.
    """
    logger.info("Creating travel planning graph")
    
    # Initialize state graph
    workflow = StateGraph(TravelState)
    
    # Add nodes
    workflow.add_node("planner", planner_agent)
    workflow.add_node("budget", budget_agent)
    workflow.add_node("flight", flight_agent)
    workflow.add_node("hotel", hotel_agent)
    workflow.add_node("places", places_agent)
    workflow.add_node("itinerary", itinerary_agent)
    workflow.add_node("guardrail", guardrail_agent)
    workflow.add_node("approval", approval_agent)
    workflow.add_node("payment", payment_agent)
    workflow.add_node("notification", notification_agent)
    
    # Add edges (linear flow)
    workflow.add_edge("planner", "budget")
    workflow.add_edge("budget", "flight")
    workflow.add_edge("flight", "hotel")
    workflow.add_edge("hotel", "places")
    workflow.add_edge("places", "itinerary")
    workflow.add_edge("itinerary", "guardrail")
    workflow.add_edge("guardrail", "approval")
    
    # Conditional edges from approval
    workflow.add_conditional_edges(
        "approval",
        _should_proceed_to_payment,
        {
            "payment": "payment",
            "end": END,
        }
    )
    
    # Final edges
    workflow.add_edge("payment", "notification")
    workflow.add_edge("notification", END)
    
    # Set entry point
    workflow.set_entry_point("planner")
    
    logger.info("Travel planning graph created successfully")
    
    return workflow.compile()


def _should_proceed_to_payment(state: TravelState) -> Literal["payment", "end"]:
    """
    Conditional routing function to determine if user approved the plan.
    
    Args:
        state: Current travel planning state.
    
    Returns:
        "payment" if approved, "end" otherwise.
    """
    if state.approved:
        logger.debug("User approved - proceeding to payment")
        return "payment"
    else:
        logger.debug("User rejected - ending workflow")
        return "end"
