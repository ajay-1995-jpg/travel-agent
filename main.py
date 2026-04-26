"""
Main entry point for the travel planning system.

Initializes the system, creates initial state, and runs the workflow.
"""

import sys
from typing import Optional
from datetime import datetime, timedelta
from models.state import TravelState
from graph.workflow import create_travel_graph
from utils.logger import get_logger
from utils.config import config


logger = get_logger(__name__)


def get_sample_travel_request() -> dict:
    """
    Get a sample travel request for demonstration.
    
    In production, this would come from user input or a database.
    
    Returns:
        Dictionary with travel request parameters.
    """
    # Sample: Family trip to Hawaii
    start_date = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    end_date = (datetime.now() + timedelta(days=37)).strftime("%Y-%m-%d")
    
    return {
        "source": "New York",
        "destination": "Honolulu, Hawaii",
        "start_date": start_date,
        "end_date": end_date,
        "budget": 5000,
        "adults": 2,
        "children": [8, 5],  # Ages 8 and 5
    }


def get_adult_travel_request() -> dict:
    """
    Get a sample adult-only travel request.
    
    Returns:
        Dictionary with travel request parameters.
    """
    start_date = (datetime.now() + timedelta(days=20)).strftime("%Y-%m-%d")
    end_date = (datetime.now() + timedelta(days=25)).strftime("%Y-%m-%d")
    
    return {
        "source": "San Francisco",
        "destination": "Paris",
        "start_date": start_date,
        "end_date": end_date,
        "budget": 4500,
        "adults": 2,
        "children": [],
    }


def initialize_state(request: dict) -> TravelState:
    """
    Initialize travel state from request.
    
    Args:
        request: Dictionary with travel parameters.
    
    Returns:
        Initialized TravelState object.
    
    Raises:
        ValueError: If required fields are missing or invalid.
    """
    logger.info("Initializing travel state")
    logger.debug(f"Request: {request}")
    
    try:
        state = TravelState(**request)
        logger.info(f"State initialized - Trip: {state.source} → {state.destination}")
        return state
    except Exception as e:
        logger.error(f"Failed to initialize state: {e}")
        raise


def run_travel_planning() -> TravelState:
    """
    Main function to run the travel planning workflow.
    
    Returns:
        Final state after workflow completion.
    
    Raises:
        Exception: If workflow fails.
    """
    logger.info("=" * 70)
    logger.info("Starting Travel Planning System")
    logger.info("=" * 70)
    
    try:
        # Get travel request (in production, this would come from user input)
        # Uncomment the one you want to test
        travel_request = get_sample_travel_request()
        # travel_request = get_adult_travel_request()
        
        # Initialize state
        initial_state = initialize_state(travel_request)
        
        # Create graph
        logger.info("Compiling workflow graph")
        graph = create_travel_graph()
        
        # Run workflow
        logger.info("Executing workflow")
        print("\n" + "=" * 70)
        print("TRAVEL PLANNING WORKFLOW INITIATED")
        print("=" * 70 + "\n")
        
        # Execute graph with state
        final_state_dict = graph.invoke(initial_state)
        
        # Convert dict back to TravelState object for easier access
        if isinstance(final_state_dict, dict):
            final_state = TravelState(**final_state_dict)
        else:
            final_state = final_state_dict
        
        logger.info("=" * 70)
        logger.info("Workflow completed successfully")
        logger.info("=" * 70)
        
        return final_state
        
    except KeyboardInterrupt:
        logger.info("Workflow interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Workflow failed with error: {e}", exc_info=True)
        raise


def main() -> None:
    """
    Application entry point.
    
    Runs the travel planning system end-to-end.
    """
    try:
        # Validate configuration
        logger.info("Validating configuration")
        config.validate_environment()
        
        # Run workflow
        final_state = run_travel_planning()
        
        # Log final state summary
        logger.info("Final State Summary:")
        logger.info(f"  Source: {final_state.source}")
        logger.info(f"  Destination: {final_state.destination}")
        logger.info(f"  Total Cost: ${final_state.total_cost}")
        logger.info(f"  Budget: ${final_state.budget}")
        logger.info(f"  Approved: {final_state.approved}")
        
        if final_state.error:
            logger.warning(f"Errors encountered: {final_state.error}")
        
        logger.info("Travel planning system completed")
        
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
