"""
State definition for the travel planning system.

This module defines the central state object using Pydantic models
to ensure type safety and validation throughout the system.
"""

from typing import Optional, Any
from pydantic import BaseModel, Field
from datetime import datetime


class TravelState(BaseModel):
    """
    Central state object for travel planning workflow.
    
    User Input Fields:
        source: Starting location
        destination: Target location
        start_date: Trip start date (YYYY-MM-DD format)
        end_date: Trip end date (YYYY-MM-DD format)
        budget: Total budget in USD
        adults: Number of adults
        children: List of children ages
    
    Intermediate Fields:
        flight: Flight booking details
        hotel: Hotel booking details
        places: Suggested places to visit
        itinerary: Day-wise plan
        total_cost: Calculated total cost
        approved: User approval status
        error: Any error messages
    """
    
    # User Input Fields
    source: str = Field(description="Starting location")
    destination: str = Field(description="Target travel destination")
    start_date: str = Field(description="Trip start date (YYYY-MM-DD)")
    end_date: str = Field(description="Trip end date (YYYY-MM-DD)")
    budget: int = Field(description="Total budget in USD", ge=0)
    adults: int = Field(description="Number of adults", ge=1)
    children: list[int] = Field(default_factory=list, description="Ages of children")
    
    # Intermediate Fields
    flight: Optional[dict[str, Any]] = Field(default=None, description="Flight booking details")
    hotel: Optional[dict[str, Any]] = Field(default=None, description="Hotel booking details")
    places: Optional[list[str]] = Field(default=None, description="Suggested places to visit")
    itinerary: Optional[str] = Field(default=None, description="Day-wise travel plan")
    planning_insights: Optional[str] = Field(default=None, description="LLM-generated planning insights from the planner agent")
    total_cost: int = Field(default=0, description="Calculated total cost")
    approved: bool = Field(default=False, description="User approval status")
    error: Optional[str] = Field(default=None, description="Error messages if any")
    
    # Internal tracking
    trip_duration: Optional[int] = Field(default=None, description="Number of days")
    travelers_count: Optional[int] = Field(default=None, description="Total number of travelers")
    
    class Config:
        """Pydantic configuration."""
        validate_assignment = True
    
    def calculate_travelers(self) -> int:
        """Calculate total number of travelers."""
        return self.adults + len(self.children)
    
    def calculate_duration(self) -> int:
        """Calculate trip duration in days."""
        try:
            start = datetime.strptime(self.start_date, "%Y-%m-%d")
            end = datetime.strptime(self.end_date, "%Y-%m-%d")
            return (end - start).days + 1
        except ValueError:
            return 0
    
    def to_dict_for_llm(self) -> dict[str, Any]:
        """Convert state to dictionary for LLM processing."""
        return self.model_dump()
