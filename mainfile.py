#!/usr/bin/env python3
"""
Personalized Trip Planning Multi-Agent System using CrewAI
"""

import os
from typing import List, Dict, Any
from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
# Removed ChatOpenAI import - using Gemini instead
from pydantic import BaseModel
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set up your API keys (add these to your .env file)
from crewai import LLM

# Get API keys from environment variables
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_API_MODEL_NAME = os.getenv("GOOGLE_API_MODEL_NAME", "gemini/gemini-2.0-flash")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please add it to your .env file.")

os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY
os.environ["GOOGLE_API_MODEL_NAME"] = GOOGLE_API_MODEL_NAME

llm = LLM(
    model=GOOGLE_API_MODEL_NAME,
    api_key=GOOGLE_API_KEY
)

class TripDetails(BaseModel):
    destination: str
    duration: str
    budget: str
    interests: List[str]
    travel_dates: str

class AttractionInfo(BaseModel):
    name: str
    description: str
    location: str
    rating: float
    estimated_time: str

class RestaurantInfo(BaseModel):
    name: str
    cuisine: str
    price_range: str
    rating: float
    location: str

class TransportationInfo(BaseModel):
    mode: str
    cost: str
    duration: str
    details: str

class OptimizedItinerary(BaseModel):
    day_by_day_schedule: List[Dict[str, Any]]
    total_estimated_cost: str
    transportation_plan: Dict[str, Any]
    restaurant_recommendations: List[RestaurantInfo]
    must_visit_attractions: List[AttractionInfo]
    optimization_notes: str

@CrewBase
class TripPlanningCrew():
    """CrewAI Trip Planning Multi-Agent System"""
    
    # Initialize tools
    search_tool = SerperDevTool()
    scrape_tool = ScrapeWebsiteTool()
    
    # Configure LLMs
    def __init__(self):
        # Use the global Gemini LLM for all tasks
        self.llm = llm
        self.manager_llm = llm
        self.function_calling_llm = llm

    @agent
    def attractions_researcher(self) -> Agent:
        """Agent responsible for researching tourist attractions"""
        return Agent(
            role='Attractions Research Specialist',
            goal='Research and compile comprehensive information about tourist attractions, landmarks, and activities for the specified destination',
            backstory="""You are a seasoned travel researcher who specializes in discovering 
            the best attractions, hidden gems, and must-visit places. You have extensive knowledge 
            about tourist destinations worldwide and excel at finding detailed information about 
            opening hours, ticket prices, user reviews, and practical visiting tips.""",
            verbose=True,
            allow_delegation=False,
            tools=[self.search_tool, self.scrape_tool],
            llm=self.llm,
            function_calling_llm=self.function_calling_llm
        )

    @agent
    def restaurant_researcher(self) -> Agent:
        """Agent responsible for researching restaurants and dining options"""
        return Agent(
            role='Restaurant Research Specialist',
            goal='Research and compile information about restaurants, cafes, and dining experiences that match the travelers preferences and budget',
            backstory="""You are a food and dining expert who knows the culinary landscape 
            of destinations around the world. You specialize in finding restaurants that offer 
            great value, authentic local cuisine, and memorable dining experiences. You always 
            consider dietary restrictions, budget constraints, and location convenience.""",
            verbose=True,
            allow_delegation=False,
            tools=[self.search_tool, self.scrape_tool],
            llm=self.llm,
            function_calling_llm=self.function_calling_llm
        )

    @agent
    def transportation_researcher(self) -> Agent:
        """Agent responsible for researching transportation options"""
        return Agent(
            role='Transportation Research Specialist',
            goal='Research and analyze all transportation options including flights, local transport, car rentals, and intercity travel for the destination',
            backstory="""You are a transportation logistics expert who understands the intricacies 
            of travel planning. You excel at finding the most efficient and cost-effective ways to 
            get around, whether it's booking flights, understanding public transit systems, or 
            evaluating car rental options. You always consider factors like cost, time, comfort, and convenience.""",
            verbose=True,
            allow_delegation=False,
            tools=[self.search_tool, self.scrape_tool],
            llm=self.llm,
            function_calling_llm=self.function_calling_llm
        )

    @agent
    def davinci_synthesizer(self) -> Agent:
        """DaVinci - Master synthesizer agent for compiling research into itinerary"""
        return Agent(
            role='Master Travel Synthesizer (DaVinci)',
            goal='Synthesize all research data from attraction, restaurant, and transportation teams to create a comprehensive and well-structured travel itinerary',
            backstory="""You are DaVinci, a master travel planner with the analytical mind of 
            Leonardo da Vinci. You excel at synthesizing complex information from multiple sources 
            and creating harmonious, well-balanced travel experiences. Your strength lies in seeing 
            the big picture while paying attention to practical details. You create itineraries that 
            flow naturally and maximize the traveler's experience.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    @agent
    def einstein_optimizer(self) -> Agent:
        """Einstein - Final optimization agent for logistics and efficiency"""
        return Agent(
            role='Travel Logistics Optimizer (Einstein)',
            goal='Optimize the travel itinerary for maximum efficiency, cost-effectiveness, and logical flow while ensuring all practical constraints are met',
            backstory="""You are Einstein, a brilliant optimizer who approaches travel planning 
            with scientific precision. Your genius lies in optimizing complex systems - in this case, 
            travel itineraries. You consider factors like travel time between locations, opening hours, 
            weather patterns, crowd levels, and budget optimization. You ensure that every minute and 
            dollar is used most effectively.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    # PHASE 1: PARALLEL RESEARCH TASKS
    @task
    def research_attractions_task(self) -> Task:
        """Task 1a: Research tourist attractions and activities"""
        return Task(
            description="""Research comprehensive information about tourist attractions for {destination}.
            
            Your research should include:
            1. Top 15-20 tourist attractions and landmarks
            2. Hidden gems and local favorites
            3. Opening hours, ticket prices, and booking requirements
            4. User ratings and reviews
            5. Estimated time needed for each attraction
            6. Best times to visit (to avoid crowds)
            7. Accessibility information
            8. Photography/tour policies
            
            Consider the trip duration ({duration}), budget ({budget}), 
            travel dates ({travel_dates}), and interests ({interests}).
            
            Provide detailed, practical information that will help create an amazing itinerary.""",
            expected_output="""A detailed report containing:
            - List of 15-20 attractions with complete details
            - Categorization by type (museums, landmarks, nature, entertainment)
            - Practical visiting information (hours, costs, duration)
            - Recommendations based on interests and season
            - Insider tips and local favorites""",
            agent=self.attractions_researcher()
        )

    @task
    def research_restaurants_task(self) -> Task:
        """Task 1b: Research restaurants and dining options"""
        return Task(
            description="""Research dining options and restaurants for {destination}.
            
            Your research should include:
            1. Restaurants across different price ranges fitting the budget ({budget})
            2. Local cuisine specialties and must-try dishes
            3. Highly-rated restaurants for breakfast, lunch, and dinner
            4. Street food and casual dining options
            5. Special dietary accommodations if needed
            6. Restaurant locations relative to major attractions
            7. Reservation requirements and best dining times
            8. Local food markets and culinary experiences
            
            Consider the interests ({interests}) and ensure variety in cuisine types and price points.
            
            Focus on authentic, well-reviewed options that provide great value.""",
            expected_output="""A comprehensive dining guide containing:
            - 20-25 restaurant recommendations across all price ranges
            - Local specialties and must-try dishes
            - Practical information (location, hours, reservation needs)
            - Categorization by meal type and cuisine
            - Budget-appropriate options with cost estimates""",
            agent=self.restaurant_researcher()
        )

    @task
    def research_transportation_task(self) -> Task:
        """Task 1c: Research transportation options"""
        return Task(
            description="""Research transportation options for {destination} trip.
            
            Your research should include:
            1. Flight options and costs to/from {destination}
            2. Airport transfer options (taxi, bus, train, ride-share)
            3. Local public transportation system (metro, bus, tram)
            4. Transportation passes and discount cards
            5. Car rental options and parking information
            6. Alternative transport (bikes, scooters, walking distances)
            7. Transportation between major attractions
            8. Day trip transportation options
            
            Consider the travel dates ({travel_dates}), duration ({duration}), 
            and budget ({budget}) constraints.
            
            Provide practical, cost-effective transportation solutions.""",
            expected_output="""A comprehensive transportation guide containing:
            - Flight recommendations with cost estimates
            - Complete local transportation breakdown
            - Cost comparison of different transport modes
            - Transportation passes and money-saving tips
            - Practical logistics for getting around
            - Recommendations based on itinerary and budget""",
            agent=self.transportation_researcher()
        )

    # PHASE 2: SYNTHESIS TASK
    @task
    def compile_and_create_itinerary_task(self) -> Task:
        """Task 2: DaVinci compiles research into comprehensive itinerary"""
        return Task(
            description="""As DaVinci, synthesize all research from the attractions, restaurant, and transportation teams 
            to create a comprehensive travel itinerary for {destination}.
            
            Use the research outputs to create:
            1. Day-by-day detailed itinerary combining attractions and dining
            2. Logical flow considering location proximity and opening hours
            3. Integration of transportation recommendations
            4. Balance between must-see attractions and personal interests ({interests})
            5. Realistic time allocation for each activity
            6. Meal planning that complements the daily schedule
            7. Contingency options for weather or closures
            8. Cultural insights and local etiquette tips
            
            Ensure the itinerary fits the duration ({duration}), respects the budget ({budget}), 
            and accommodates the travel dates ({travel_dates}).
            
            Create an itinerary that flows naturally and maximizes the travel experience.""",
            expected_output="""A comprehensive travel itinerary including:
            - Detailed day-by-day schedule with timings
            - Integrated dining recommendations for each day
            - Transportation instructions between locations
            - Estimated costs and budget breakdown
            - Alternative options and flexibility suggestions
            - Cultural tips and local insights
            - Emergency contacts and important information""",
            agent=self.davinci_synthesizer(),
            context=[
                self.research_attractions_task(),
                self.research_restaurants_task(), 
                self.research_transportation_task()
            ]
        )

    # PHASE 3: OPTIMIZATION TASK
    @task
    def optimize_and_finalize_task(self) -> Task:
        """Task 3: Einstein optimizes the itinerary for maximum efficiency"""
        return Task(
            description="""As Einstein, optimize the compiled itinerary for maximum efficiency, 
            cost-effectiveness, and logical flow.
            
            Your optimization should focus on:
            1. Route optimization to minimize travel time and transportation costs
            2. Schedule optimization considering opening hours and peak times
            3. Budget optimization while maintaining quality experiences
            4. Time efficiency ensuring realistic schedules without rushing
            5. Seasonal optimization based on weather and travel dates ({travel_dates})
            6. Cost-benefit analysis of different options
            7. Risk mitigation (backup plans, weather alternatives)
            8. Final quality check ensuring all requirements are met
            
            Apply scientific precision to create the most efficient and enjoyable travel experience 
            within the constraints of duration ({duration}), budget ({budget}), and interests ({interests}).
            
            Deliver a final, optimized itinerary ready for implementation.""",
            expected_output="""Final optimized itinerary with:
            - Scientifically optimized daily schedules
            - Route optimization with time and cost savings
            - Final budget breakdown with optimization notes
            - Contingency plans and alternatives
            - Efficiency metrics and time allocations
            - Final recommendations and pro tips
            - Complete logistics coordination
            - Ready-to-execute travel plan""",
            agent=self.einstein_optimizer(),
            context=[self.compile_and_create_itinerary_task()],
            output_pydantic=OptimizedItinerary
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Trip Planning crew with hierarchical process"""
        return Crew(
            agents=[
                self.attractions_researcher(),
                self.restaurant_researcher(), 
                self.transportation_researcher(),
                self.davinci_synthesizer(),
                self.einstein_optimizer()
            ],
            tasks=[
                self.research_attractions_task(),
                self.research_restaurants_task(),
                self.research_transportation_task(),
                self.compile_and_create_itinerary_task(),
                self.optimize_and_finalize_task()
            ],
            process=Process.sequential,  # Sequential process as shown in diagram
            manager_llm=self.manager_llm,  # Manager LLM for coordination
            function_calling_llm=self.function_calling_llm,  # Function calling LLM for tools
            verbose=True,
            memory=True,  # Enable memory for better context retention
            cache=True,   # Enable caching for efficiency
            max_rpm=30,   # Rate limiting
            output_log_file="trip_planning_logs.json"  # Save execution logs
        )

def run_trip_planning_crew(trip_details: dict):
    """
    Function to run the CrewAI Trip Planning system
    
    Args:
        trip_details (dict): Dictionary containing trip information
        
    Returns:
        CrewOutput: The final optimized itinerary
    """
    
    # Initialize the crew
    trip_crew = TripPlanningCrew()
    
    # Create the crew
    crew = trip_crew.crew()
    
    # Execute the crew with trip details
    result = crew.kickoff(inputs=trip_details)
    
    return result

# Example usage for Google Colab
if __name__ == "__main__":
    # Example trip details
    trip_details = {
        "destination": "Paris, France",
        "duration": "7 days",
        "budget": "$2500 per person",
        "interests": ["art", "history", "cuisine", "architecture", "museums"],
        "travel_dates": "March 15-22, 2024"
    }
    
    print("🚀 Starting CrewAI Trip Planning System...")
    print(f"Planning trip to: {trip_details['destination']}")
    print(f"Duration: {trip_details['duration']}")
    print(f"Budget: {trip_details['budget']}")
    print("=" * 60)
    
    # Run the crew
    try:
        result = run_trip_planning_crew(trip_details)
        
        print("\n✅ Trip Planning Completed Successfully!")
        print("=" * 60)
        print("\nFINAL OPTIMIZED ITINERARY:")
        print(result.raw)
        
        # If you want to access specific parts:
        if hasattr(result, 'pydantic') and result.pydantic:
            itinerary = result.pydantic
            print(f"\nTotal Estimated Cost: {itinerary.total_estimated_cost}")
            print(f"Optimization Notes: {itinerary.optimization_notes}")
        
        print("\n📊 Usage Metrics:")
        print(result.token_usage)
        
    except Exception as e:
        print(f"❌ Error occurred: {str(e)}")
        print("Please check your API keys and internet connection.")

# Additional utility functions for Google Colab

def setup_environment():
    """Helper function to set up environment in Google Colab"""
    print("Setting up CrewAI Trip Planning environment...")
    
    # Check if running in Colab
    try:
        import google.colab
        print("✅ Running in Google Colab")
        
        # Install packages if not already installed
        import subprocess
        import sys
        
        packages = [
            "crewai[tools]", 
            "langchain-openai", 
            "langchain-community", 
            "python-dotenv"
        ]
        
        for package in packages:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            
        print("✅ All packages installed successfully")
        
    except ImportError:
        print("⚠️ Not running in Google Colab - make sure to install required packages")

def setup_api_keys():
    """Setup API keys from environment variables"""
    # Load Serper API key for web search functionality
    serper_key = os.getenv("SERPER_API_KEY")
    if serper_key:
        os.environ["SERPER_API_KEY"] = serper_key
        print("✅ Serper API key loaded for web search")
    else:
        print("⚠️ SERPER_API_KEY not found - web search may be limited")
        
    # Google API key is already loaded at the top of the file
    print("✅ Using Gemini for AI operations")
    return True

# Quick start function for Google Colab users
def quick_start():
    """Quick start function for Google Colab users"""
    print("🎯 CrewAI Trip Planning - Quick Start")
    print("=" * 50)
    
    # Setup environment
    setup_environment()
    
    # Get API keys
    if not setup_api_keys():
        print("\n❌ API keys not configured. Please set them up first.")
        return
    
    # Example trip
    sample_trip = {
        "destination": "Tokyo, Japan",
        "duration": "5 days", 
        "budget": "$3000 per person",
        "interests": ["technology", "anime", "food", "temples", "shopping"],
        "travel_dates": "April 10-15, 2024"
    }
    
    print(f"\n🗾 Running sample trip planning for {sample_trip['destination']}")
    print("This may take 5-10 minutes to complete...")
    
    try:
        result = run_trip_planning_crew(sample_trip)
        print("\n🎉 Sample trip planning completed!")
        print("You can now use the run_trip_planning_crew() function with your own trip details.")
        
    except Exception as e:
        print(f"\n❌ Error in sample run: {str(e)}")
        print("Please check your API keys and try again.")

# Uncomment the line below to run quick start when the script is executed
# quick_start()